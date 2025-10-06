import re
import nltk
import spacy
from typing import List, Dict, Any, Tuple
import logging
from collections import Counter
import string

# Download required NLTK data
try:
    nltk.download('punkt', quiet=True)
    nltk.download('stopwords', quiet=True)
    nltk.download('averaged_perceptron_tagger', quiet=True)
    nltk.download('maxent_ne_chunker', quiet=True)
    nltk.download('words', quiet=True)
except:
    pass

logger = logging.getLogger(__name__)

class NLPProcessor:
    """
    Service for processing syllabus content using NLP techniques
    """
    
    def __init__(self):
        self.stop_words = set(nltk.corpus.stopwords.words('english'))
        self.stop_words.update(['course', 'subject', 'syllabus', 'unit', 'chapter', 'topic'])
        
        # Try to load spaCy model, fallback to basic processing if not available
        try:
            self.nlp = spacy.load("en_core_web_sm")
        except OSError:
            logger.warning("spaCy model 'en_core_web_sm' not found. Using basic NLP processing.")
            self.nlp = None
    
    def process_syllabus(self, text: str) -> Dict[str, Any]:
        """
        Process syllabus text to extract topics, concepts, and structure
        
        Args:
            text (str): Raw syllabus text
            
        Returns:
            Dict[str, Any]: Processed content with topics, concepts, etc.
        """
        try:
            # Clean and preprocess text
            cleaned_text = self._clean_text(text)
            
            # Extract topics and concepts
            topics = self._extract_topics(cleaned_text)
            key_concepts = self._extract_key_concepts(cleaned_text)
            subject_areas = self._extract_subject_areas(cleaned_text)
            
            # Analyze difficulty distribution
            difficulty_distribution = self._analyze_difficulty_distribution(cleaned_text)
            
            # Extract learning objectives
            learning_objectives = self._extract_learning_objectives(cleaned_text)
            
            return {
                "original_text": text,
                "cleaned_text": cleaned_text,
                "topics": topics,
                "key_concepts": key_concepts,
                "subject_areas": subject_areas,
                "difficulty_distribution": difficulty_distribution,
                "learning_objectives": learning_objectives,
                "word_count": len(cleaned_text.split()),
                "sentence_count": len(nltk.sent_tokenize(cleaned_text))
            }
            
        except Exception as e:
            logger.error(f"Error processing syllabus: {str(e)}")
            return {
                "original_text": text,
                "cleaned_text": text,
                "topics": [],
                "key_concepts": [],
                "subject_areas": [],
                "difficulty_distribution": {"easy": 0, "medium": 0, "hard": 0},
                "learning_objectives": [],
                "word_count": len(text.split()),
                "sentence_count": 1
            }
    
    def _clean_text(self, text: str) -> str:
        """
        Clean and preprocess text
        """
        # Remove extra whitespace and normalize
        text = re.sub(r'\s+', ' ', text)
        
        # Remove special characters but keep punctuation for sentences
        text = re.sub(r'[^\w\s\.\,\!\?\;]', ' ', text)
        
        # Remove page numbers and headers
        text = re.sub(r'^\d+\s*$', '', text, flags=re.MULTILINE)
        text = re.sub(r'^Page \d+$', '', text, flags=re.MULTILINE)
        
        return text.strip()
    
    def _extract_topics(self, text: str) -> List[str]:
        """
        Extract main topics from syllabus text
        """
        topics = []
        
        # Look for common topic patterns
        topic_patterns = [
            r'(?:Unit|Chapter|Module|Topic)\s*\d*[:\-]?\s*([^\n]+)',
            r'(?:Subject|Area|Field)\s*[:\-]?\s*([^\n]+)',
            r'^([A-Z][^.\n]{10,50})$',  # Capitalized lines that might be topics
        ]
        
        for pattern in topic_patterns:
            matches = re.findall(pattern, text, re.MULTILINE | re.IGNORECASE)
            topics.extend([match.strip() for match in matches if len(match.strip()) > 5])
        
        # Use spaCy for better topic extraction if available
        if self.nlp:
            doc = self.nlp(text)
            for sent in doc.sents:
                if len(sent.text.strip()) > 20 and any(word.pos_ in ['NOUN', 'PROPN'] for word in sent):
                    topics.append(sent.text.strip())
        
        # Remove duplicates and clean
        topics = list(set(topics))
        topics = [topic for topic in topics if len(topic) > 10 and len(topic) < 200]
        
        return topics[:20]  # Limit to top 20 topics
    
    def _extract_key_concepts(self, text: str) -> List[str]:
        """
        Extract key concepts and terms from text
        """
        concepts = []
        
        # Find capitalized terms (potential concepts)
        capitalized_terms = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', text)
        concepts.extend(capitalized_terms)
        
        # Find terms in quotes or brackets
        quoted_terms = re.findall(r'["\']([^"\']+)["\']', text)
        bracketed_terms = re.findall(r'\[([^\]]+)\]', text)
        concepts.extend(quoted_terms + bracketed_terms)
        
        # Use spaCy for named entity recognition if available
        if self.nlp:
            doc = self.nlp(text)
            for ent in doc.ents:
                if ent.label_ in ['PERSON', 'ORG', 'GPE', 'EVENT', 'WORK_OF_ART']:
                    concepts.append(ent.text)
        
        # Clean and deduplicate
        concepts = [concept.strip() for concept in concepts if len(concept.strip()) > 2]
        concepts = list(set(concepts))
        
        return concepts[:30]  # Limit to top 30 concepts
    
    def _extract_subject_areas(self, text: str) -> List[str]:
        """
        Extract main subject areas from the syllabus
        """
        subject_areas = []
        
        # Common subject area keywords
        subject_keywords = [
            'mathematics', 'physics', 'chemistry', 'biology', 'computer science',
            'engineering', 'programming', 'algorithms', 'data structures',
            'database', 'networking', 'software', 'hardware', 'artificial intelligence',
            'machine learning', 'statistics', 'probability', 'calculus', 'algebra'
        ]
        
        text_lower = text.lower()
        for keyword in subject_keywords:
            if keyword in text_lower:
                subject_areas.append(keyword.title())
        
        return list(set(subject_areas))
    
    def _analyze_difficulty_distribution(self, text: str) -> Dict[str, int]:
        """
        Analyze the difficulty level distribution in the syllabus
        """
        difficulty_keywords = {
            'easy': ['basic', 'introduction', 'fundamental', 'simple', 'elementary'],
            'medium': ['intermediate', 'advanced', 'complex', 'detailed', 'comprehensive'],
            'hard': ['expert', 'specialized', 'research', 'theoretical', 'sophisticated']
        }
        
        text_lower = text.lower()
        distribution = {'easy': 0, 'medium': 0, 'hard': 0}
        
        for level, keywords in difficulty_keywords.items():
            for keyword in keywords:
                distribution[level] += text_lower.count(keyword)
        
        return distribution
    
    def _extract_learning_objectives(self, text: str) -> List[str]:
        """
        Extract learning objectives from the syllabus
        """
        objectives = []
        
        # Look for objective patterns
        objective_patterns = [
            r'(?:objective|goal|outcome|aim|target)[s]?\s*[:\-]?\s*([^\n]+)',
            r'(?:student|learner|participant)[s]?\s*(?:will|should|must)\s+([^\n]+)',
            r'(?:understand|learn|know|apply|analyze|evaluate|create)\s+([^\n]+)',
        ]
        
        for pattern in objective_patterns:
            matches = re.findall(pattern, text, re.MULTILINE | re.IGNORECASE)
            objectives.extend([match.strip() for match in matches if len(match.strip()) > 10])
        
        return objectives[:15]  # Limit to top 15 objectives
    
    def extract_question_topics(self, text: str, num_topics: int = 5) -> List[str]:
        """
        Extract topics that are suitable for question generation
        
        Args:
            text (str): Syllabus text
            num_topics (int): Number of topics to extract
            
        Returns:
            List[str]: List of topics suitable for questions
        """
        processed = self.process_syllabus(text)
        topics = processed.get('topics', [])
        concepts = processed.get('key_concepts', [])
        
        # Combine and prioritize topics
        all_topics = topics + concepts
        all_topics = [topic for topic in all_topics if len(topic) > 5 and len(topic) < 100]
        
        # Remove duplicates while preserving order
        unique_topics = []
        for topic in all_topics:
            if topic not in unique_topics:
                unique_topics.append(topic)
        
        return unique_topics[:num_topics]

import random
import re
from typing import List, Dict, Any
import logging
from models.schemas import QuestionType, DifficultyLevel, GeneratedQuestion

logger = logging.getLogger(__name__)

class QuestionGenerator:
    """
    Service for generating questions based on syllabus content and patterns
    """
    
    def __init__(self):
        self.question_templates = {
            QuestionType.SHORT_ANSWER: [
                "What is {concept}?",
                "Define {concept}.",
                "Explain {concept} briefly.",
                "What are the main features of {concept}?",
                "List the key components of {concept}.",
                "What is the purpose of {concept}?",
                "How does {concept} work?",
                "What are the advantages of {concept}?",
                "What are the disadvantages of {concept}?",
                "Compare {concept1} and {concept2}."
            ],
            QuestionType.LONG_ANSWER: [
                "Explain {concept} in detail with examples.",
                "Discuss the importance of {concept} in {context}.",
                "Analyze the working principle of {concept}.",
                "Describe the process of {concept} step by step.",
                "Evaluate the impact of {concept} on {context}.",
                "Compare and contrast {concept1} and {concept2}.",
                "Explain the relationship between {concept1} and {concept2}.",
                "Discuss the applications of {concept} in real-world scenarios.",
                "Analyze the advantages and disadvantages of {concept}.",
                "Explain the theoretical foundation of {concept}."
            ],
            QuestionType.MULTIPLE_CHOICE: [
                "Which of the following best describes {concept}?",
                "What is the primary purpose of {concept}?",
                "Which statement about {concept} is correct?",
                "What is the main advantage of {concept}?",
                "Which of the following is a characteristic of {concept}?"
            ],
            QuestionType.TRUE_FALSE: [
                "{concept} is used for {purpose}.",
                "{concept} has the following characteristics: {characteristics}.",
                "The main advantage of {concept} is {advantage}.",
                "{concept} is primarily used in {context}.",
                "One of the key features of {concept} is {feature}."
            ],
            QuestionType.FILL_IN_BLANKS: [
                "{concept} is a type of _______.",
                "The main purpose of {concept} is to _______.",
                "{concept} is commonly used in _______.",
                "One of the key features of {concept} is _______.",
                "{concept} works by _______."
            ],
            QuestionType.ESSAY: [
                "Write a comprehensive essay on {concept}, covering its definition, importance, applications, and future prospects.",
                "Discuss the evolution and impact of {concept} in modern technology.",
                "Analyze the role of {concept} in solving real-world problems.",
                "Evaluate the significance of {concept} in the context of {context}.",
                "Critically examine the advantages and limitations of {concept}."
            ]
        }
        
        self.difficulty_modifiers = {
            DifficultyLevel.EASY: {
                "keywords": ["basic", "simple", "fundamental", "introduction"],
                "complexity": "low"
            },
            DifficultyLevel.MEDIUM: {
                "keywords": ["intermediate", "detailed", "comprehensive", "analysis"],
                "complexity": "medium"
            },
            DifficultyLevel.HARD: {
                "keywords": ["advanced", "complex", "sophisticated", "expert"],
                "complexity": "high"
            }
        }
    
    def generate_questions(
        self,
        syllabus_content: Dict[str, Any],
        section_name: str,
        question_type: QuestionType,
        number_of_questions: int,
        marks_per_question: int,
        difficulty_level: DifficultyLevel
    ) -> List[GeneratedQuestion]:
        """
        Generate questions for a specific section based on syllabus content
        
        Args:
            syllabus_content: Processed syllabus content
            section_name: Name of the section
            question_type: Type of questions to generate
            number_of_questions: Number of questions to generate
            marks_per_question: Marks per question
            difficulty_level: Difficulty level of questions
            
        Returns:
            List[GeneratedQuestion]: Generated questions
        """
        try:
            questions = []
            topics = syllabus_content.get('topics', [])
            concepts = syllabus_content.get('key_concepts', [])
            
            # Combine topics and concepts for question generation
            available_content = topics + concepts
            
            if not available_content:
                # Fallback content if no topics/concepts found
                available_content = self._extract_fallback_content(syllabus_content.get('cleaned_text', ''))
            
            for i in range(number_of_questions):
                question = self._generate_single_question(
                    available_content=available_content,
                    question_type=question_type,
                    difficulty_level=difficulty_level,
                    question_number=i + 1
                )
                
                if question:
                    questions.append(question)
            
            return questions
            
        except Exception as e:
            logger.error(f"Error generating questions: {str(e)}")
            return []
    
    def _generate_single_question(
        self,
        available_content: List[str],
        question_type: QuestionType,
        difficulty_level: DifficultyLevel,
        question_number: int
    ) -> GeneratedQuestion:
        """
        Generate a single question based on the parameters
        """
        try:
            # Select content for question generation
            content = random.choice(available_content) if available_content else "general topic"
            
            # Get question template
            template = random.choice(self.question_templates.get(question_type, ["Explain {concept}."]))
            
            # Generate question text
            question_text = self._format_question_template(template, content, difficulty_level)
            
            # Generate options for multiple choice questions
            options = []
            if question_type == QuestionType.MULTIPLE_CHOICE:
                options = self._generate_multiple_choice_options(content, difficulty_level)
            
            # Create the question object
            question = GeneratedQuestion(
                question_text=question_text,
                marks=5,  # Default marks, will be overridden by the caller
                difficulty=difficulty_level,
                topic=content,
                question_type=question_type
            )
            
            return question
            
        except Exception as e:
            logger.error(f"Error generating single question: {str(e)}")
            return None
    
    def _format_question_template(self, template: str, content: str, difficulty_level: DifficultyLevel) -> str:
        """
        Format question template with content and difficulty modifiers
        """
        # Clean content for use in questions
        clean_content = self._clean_content_for_question(content)
        
        # Apply difficulty modifiers
        if difficulty_level == DifficultyLevel.EASY:
            template = template.replace("{concept}", f"the basic concept of {clean_content}")
        elif difficulty_level == DifficultyLevel.MEDIUM:
            template = template.replace("{concept}", f"{clean_content}")
        else:  # HARD
            template = template.replace("{concept}", f"the advanced aspects of {clean_content}")
        
        # Handle multiple concepts in template
        if "{concept1}" in template and "{concept2}" in template:
            concepts = self._get_multiple_concepts(clean_content)
            template = template.replace("{concept1}", concepts[0])
            template = template.replace("{concept2}", concepts[1])
        
        # Add context if needed
        if "{context}" in template:
            context = self._get_context_for_content(clean_content)
            template = template.replace("{context}", context)
        
        return template
    
    def _clean_content_for_question(self, content: str) -> str:
        """
        Clean content to make it suitable for question generation
        """
        # Remove extra whitespace
        content = re.sub(r'\s+', ' ', content.strip())
        
        # Remove special characters but keep basic punctuation
        content = re.sub(r'[^\w\s\.\,\!\?]', '', content)
        
        # Capitalize first letter
        content = content.capitalize()
        
        return content
    
    def _get_multiple_concepts(self, content: str) -> List[str]:
        """
        Extract multiple concepts from content for comparison questions
        """
        # Split by common separators
        concepts = re.split(r'[,;]|\sand\s', content)
        concepts = [c.strip() for c in concepts if c.strip()]
        
        if len(concepts) >= 2:
            return concepts[:2]
        else:
            # Generate a related concept
            related_concept = f"related {concepts[0]}" if concepts else "related concept"
            return [concepts[0] if concepts else "main concept", related_concept]
    
    def _get_context_for_content(self, content: str) -> str:
        """
        Generate context for the content
        """
        contexts = [
            "modern technology",
            "academic research",
            "industry applications",
            "educational settings",
            "professional practice"
        ]
        return random.choice(contexts)
    
    def _generate_multiple_choice_options(self, content: str, difficulty_level: DifficultyLevel) -> List[str]:
        """
        Generate options for multiple choice questions
        """
        # This is a simplified version - in a real implementation,
        # you would use more sophisticated techniques
        options = [
            f"Option A related to {content}",
            f"Option B about {content}",
            f"Option C regarding {content}",
            f"Option D concerning {content}"
        ]
        return options
    
    def _extract_fallback_content(self, text: str) -> List[str]:
        """
        Extract content from text when no topics/concepts are found
        """
        # Simple extraction of capitalized words and phrases
        content = re.findall(r'\b[A-Z][a-z]+(?:\s+[A-Z][a-z]+)*\b', text)
        return content[:10]  # Limit to 10 items
    
    def generate_question_bank(self, syllabus_content: Dict[str, Any], num_questions: int = 50) -> List[GeneratedQuestion]:
        """
        Generate a comprehensive question bank from syllabus content
        
        Args:
            syllabus_content: Processed syllabus content
            num_questions: Number of questions to generate
            
        Returns:
            List[GeneratedQuestion]: Generated question bank
        """
        question_bank = []
        
        # Generate questions of different types
        question_types = [QuestionType.SHORT_ANSWER, QuestionType.LONG_ANSWER, QuestionType.MULTIPLE_CHOICE]
        questions_per_type = num_questions // len(question_types)
        
        for question_type in question_types:
            questions = self.generate_questions(
                syllabus_content=syllabus_content,
                section_name="Question Bank",
                question_type=question_type,
                number_of_questions=questions_per_type,
                marks_per_question=5,
                difficulty_level=DifficultyLevel.MEDIUM
            )
            question_bank.extend(questions)
        
        return question_bank

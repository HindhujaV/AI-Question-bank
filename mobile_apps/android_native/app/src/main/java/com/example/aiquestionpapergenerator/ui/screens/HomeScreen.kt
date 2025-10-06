package com.example.aiquestionpapergenerator.ui.screens

import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.aiquestionpapergenerator.data.models.QuestionPaperPattern
import com.example.aiquestionpapergenerator.data.models.Section
import com.example.aiquestionpapergenerator.data.models.QuestionType
import com.example.aiquestionpapergenerator.data.models.DifficultyLevel

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun HomeScreen() {
    var currentScreen by remember { mutableStateOf("login") }
    var selectedFile by remember { mutableStateOf<String?>(null) }
    var generatedDocument by remember { mutableStateOf<String?>(null) }
    var currentUser by remember { mutableStateOf<String?>(null) }
    var userType by remember { mutableStateOf<String?>(null) }
    var sections by remember { mutableStateOf<List<Section>>(emptyList()) }
    
    Scaffold(
        topBar = {
            TopAppBar(
                title = { Text("AI Question Paper Generator") },
                colors = TopAppBarDefaults.topAppBarColors(
                    containerColor = MaterialTheme.colorScheme.primary,
                    titleContentColor = MaterialTheme.colorScheme.onPrimary
                )
            )
        }
    ) { paddingValues ->
        LazyColumn(
            modifier = Modifier
                .fillMaxSize()
                .padding(paddingValues)
                .padding(16.dp),
            verticalArrangement = Arrangement.spacedBy(16.dp)
        ) {
            when (currentScreen) {
                "login" -> {
                    item {
                        LoginScreen(
                            onLoginSuccess = { username, type ->
                                currentUser = username
                                userType = type
                                currentScreen = "home"
                                // Initialize default sections based on user type
                                sections = when (type) {
                                    "Teacher", "Administrator" -> listOf(
                                        Section(
                                            section_name = "Section A",
                                            question_type = "short_answer",
                                            number_of_questions = 5,
                                            marks_per_question = 10,
                                            difficulty_level = "easy",
                                            instructions = "Answer all questions in Section A"
                                        ),
                                        Section(
                                            section_name = "Section B",
                                            question_type = "long_answer",
                                            number_of_questions = 3,
                                            marks_per_question = 15,
                                            difficulty_level = "medium",
                                            instructions = "Answer any two questions in Section B"
                                        )
                                    )
                                    "Student" -> listOf(
                                        Section(
                                            section_name = "Section A",
                                            question_type = "short_answer",
                                            number_of_questions = 3,
                                            marks_per_question = 10,
                                            difficulty_level = "easy",
                                            instructions = "Answer all questions in Section A"
                                        )
                                    )
                                    else -> emptyList()
                                }
                            }
                        )
                    }
                }
                "home" -> {
                    item {
                        WelcomeCard(
                            onUploadClick = { currentScreen = "upload" },
                            onGenerateClick = { currentScreen = "sections" }
                        )
                    }
                }
                "upload" -> {
                    item {
                        UploadScreen(
                            onBackClick = { currentScreen = "home" },
                            onFileSelected = { selectedFile = it }
                        )
                    }
                }
                "sections" -> {
                    item {
                        SectionSelectionScreen(
                            sections = sections,
                            onSectionsChanged = { sections = it },
                            onContinue = { currentScreen = "generate" }
                        )
                    }
                }
                "generate" -> {
                    item {
                        GenerateScreen(
                            onBackClick = { currentScreen = "sections" },
                            onDocumentGenerated = { generatedDocument = it }
                        )
                    }
                }
            }
        }
    }
}

@Composable
fun WelcomeCard(
    onUploadClick: () -> Unit,
    onGenerateClick: () -> Unit
) {
    Card(
        modifier = Modifier.fillMaxWidth(),
        elevation = CardDefaults.cardElevation(defaultElevation = 8.dp)
    ) {
        Column(
            modifier = Modifier.padding(24.dp),
            horizontalAlignment = Alignment.CenterHorizontally
        ) {
            Text(
                text = "🎓 AI Question Paper Generator",
                fontSize = 24.sp,
                fontWeight = FontWeight.Bold,
                textAlign = TextAlign.Center,
                modifier = Modifier.padding(bottom = 16.dp)
            )
            
            Text(
                text = "Generate professional question papers from syllabus content using AI",
                fontSize = 16.sp,
                textAlign = TextAlign.Center,
                modifier = Modifier.padding(bottom = 24.dp)
            )
            
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Button(
                    onClick = onUploadClick,
                    modifier = Modifier.weight(1f)
                ) {
                    Icon(Icons.Default.Upload, contentDescription = null)
                    Spacer(modifier = Modifier.width(8.dp))
                    Text("Upload Syllabus")
                }
                
                Button(
                    onClick = onGenerateClick,
                    modifier = Modifier.weight(1f)
                ) {
                    Icon(Icons.Default.AutoAwesome, contentDescription = null)
                    Spacer(modifier = Modifier.width(8.dp))
                    Text("Generate")
                }
            }
        }
    }
}

@Composable
fun UploadScreen(
    onBackClick: () -> Unit,
    onFileSelected: (String) -> Unit
) {
    Card(
        modifier = Modifier.fillMaxWidth(),
        elevation = CardDefaults.cardElevation(defaultElevation = 8.dp)
    ) {
        Column(
            modifier = Modifier.padding(24.dp)
        ) {
            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier.padding(bottom = 16.dp)
            ) {
                IconButton(onClick = onBackClick) {
                    Icon(Icons.Default.ArrowBack, contentDescription = "Back")
                }
                Text(
                    text = "Upload Syllabus",
                    fontSize = 20.sp,
                    fontWeight = FontWeight.Bold
                )
            }
            
            Text(
                text = "Upload your syllabus file (PDF or TXT) to generate question papers",
                fontSize = 16.sp,
                modifier = Modifier.padding(bottom = 16.dp)
            )
            
            Button(
                onClick = { onFileSelected("sample_syllabus.pdf") },
                modifier = Modifier.fillMaxWidth()
            ) {
                Icon(Icons.Default.AttachFile, contentDescription = null)
                Spacer(modifier = Modifier.width(8.dp))
                Text("Select File")
            }
        }
    }
}

@Composable
fun GenerateScreen(
    onBackClick: () -> Unit,
    onDocumentGenerated: (String) -> Unit
) {
    var subjectName by remember { mutableStateOf("Computer Science") }
    var courseCode by remember { mutableStateOf("CS101") }
    var totalMarks by remember { mutableStateOf(100) }
    var duration by remember { mutableStateOf("3 hours") }
    var isGenerating by remember { mutableStateOf(false) }
    
    Card(
        modifier = Modifier.fillMaxWidth(),
        elevation = CardDefaults.cardElevation(defaultElevation = 8.dp)
    ) {
        Column(
            modifier = Modifier.padding(24.dp)
        ) {
            Row(
                verticalAlignment = Alignment.CenterVertically,
                modifier = Modifier.padding(bottom = 16.dp)
            ) {
                IconButton(onClick = onBackClick) {
                    Icon(Icons.Default.ArrowBack, contentDescription = "Back")
                }
                Text(
                    text = "Generate Question Paper",
                    fontSize = 20.sp,
                    fontWeight = FontWeight.Bold
                )
            }
            
            OutlinedTextField(
                value = subjectName,
                onValueChange = { subjectName = it },
                label = { Text("Subject Name") },
                modifier = Modifier.fillMaxWidth(),
                enabled = !isGenerating
            )
            
            Spacer(modifier = Modifier.height(16.dp))
            
            OutlinedTextField(
                value = courseCode,
                onValueChange = { courseCode = it },
                label = { Text("Course Code") },
                modifier = Modifier.fillMaxWidth(),
                enabled = !isGenerating
            )
            
            Spacer(modifier = Modifier.height(16.dp))
            
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(16.dp)
            ) {
                OutlinedTextField(
                    value = totalMarks.toString(),
                    onValueChange = { totalMarks = it.toIntOrNull() ?: 100 },
                    label = { Text("Total Marks") },
                    modifier = Modifier.weight(1f),
                    enabled = !isGenerating
                )
                
                OutlinedTextField(
                    value = duration,
                    onValueChange = { duration = it },
                    label = { Text("Duration") },
                    modifier = Modifier.weight(1f),
                    enabled = !isGenerating
                )
            }
            
            Spacer(modifier = Modifier.height(24.dp))
            
            Button(
                onClick = {
                    isGenerating = true
                    // Simulate generation
                    onDocumentGenerated("question_paper.docx")
                    isGenerating = false
                },
                modifier = Modifier.fillMaxWidth(),
                enabled = !isGenerating
            ) {
                if (isGenerating) {
                    CircularProgressIndicator(
                        modifier = Modifier.size(16.dp),
                        color = MaterialTheme.colorScheme.onPrimary
                    )
                    Spacer(modifier = Modifier.width(8.dp))
                }
                Text(if (isGenerating) "Generating..." else "Generate Question Paper")
            }
        }
    }
}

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
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.example.aiquestionpapergenerator.data.models.Section

@OptIn(ExperimentalMaterial3Api::class)
@Composable
fun SectionSelectionScreen(
    sections: List<Section>,
    onSectionsChanged: (List<Section>) -> Unit,
    onContinue: () -> Unit
) {
    var showAddSectionDialog by remember { mutableStateOf(false) }

    Column(
        modifier = Modifier
            .fillMaxSize()
            .padding(16.dp)
    ) {
        Text(
            text = "Select Question Paper Sections",
            fontSize = 24.sp,
            fontWeight = FontWeight.Bold,
            color = MaterialTheme.colorScheme.primary
        )
        
        Spacer(modifier = Modifier.height(8.dp))
        
        Text(
            text = "Configure the sections for your question paper",
            fontSize = 16.sp,
            color = MaterialTheme.colorScheme.onSurfaceVariant
        )
        
        Spacer(modifier = Modifier.height(24.dp))

        LazyColumn(
            verticalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            items(sections.size) { index ->
                SectionCard(
                    section = sections[index],
                    onUpdate = { updatedSection ->
                        val updatedSections = sections.toMutableList()
                        updatedSections[index] = updatedSection
                        onSectionsChanged(updatedSections)
                    },
                    onRemove = {
                        val updatedSections = sections.toMutableList()
                        updatedSections.removeAt(index)
                        onSectionsChanged(updatedSections)
                    }
                )
            }
        }

        Spacer(modifier = Modifier.height(16.dp))

        Row(
            modifier = Modifier.fillMaxWidth(),
            horizontalArrangement = Arrangement.spacedBy(12.dp)
        ) {
            OutlinedButton(
                onClick = { showAddSectionDialog = true },
                modifier = Modifier.weight(1f)
            ) {
                Icon(Icons.Default.Add, contentDescription = null)
                Spacer(modifier = Modifier.width(8.dp))
                Text("Add Section")
            }

            Button(
                onClick = onContinue,
                modifier = Modifier.weight(1f),
                enabled = sections.isNotEmpty()
            ) {
                Text("Continue")
            }
        }
    }

    if (showAddSectionDialog) {
        AddSectionDialog(
            onDismiss = { showAddSectionDialog = false },
            onAdd = { newSection ->
                val updatedSections = sections.toMutableList()
                updatedSections.add(newSection)
                onSectionsChanged(updatedSections)
                showAddSectionDialog = false
            }
        )
    }
}

@Composable
fun SectionCard(
    section: Section,
    onUpdate: (Section) -> Unit,
    onRemove: () -> Unit
) {
    Card(
        modifier = Modifier.fillMaxWidth(),
        elevation = CardDefaults.cardElevation(defaultElevation = 4.dp)
    ) {
        Column(
            modifier = Modifier.padding(16.dp)
        ) {
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.SpaceBetween,
                verticalAlignment = Alignment.CenterVertically
            ) {
                Text(
                    text = section.section_name,
                    fontSize = 18.sp,
                    fontWeight = FontWeight.Bold,
                    color = MaterialTheme.colorScheme.primary
                )
                
                IconButton(onClick = onRemove) {
                    Icon(
                        Icons.Default.Delete,
                        contentDescription = "Remove section",
                        tint = MaterialTheme.colorScheme.error
                    )
                }
            }
            
            Spacer(modifier = Modifier.height(12.dp))
            
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Column(modifier = Modifier.weight(1f)) {
                    Text(
                        text = "Question Type",
                        fontSize = 12.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                    var expanded by remember { mutableStateOf(false) }
                    ExposedDropdownMenuBox(
                        expanded = expanded,
                        onExpandedChange = { expanded = !expanded }
                    ) {
                        OutlinedTextField(
                            value = section.question_type.replace("_", " ").replaceFirstChar { it.uppercase() },
                            onValueChange = { },
                            readOnly = true,
                            modifier = Modifier
                                .fillMaxWidth()
                                .menuAnchor()
                        )
                        
                        ExposedDropdownMenu(
                            expanded = expanded,
                            onDismissRequest = { expanded = false }
                        ) {
                            listOf("short_answer", "long_answer", "multiple_choice", "true_false").forEach { type ->
                                DropdownMenuItem(
                                    text = { Text(type.replace("_", " ").replaceFirstChar { it.uppercase() }) },
                                    onClick = {
                                        onUpdate(section.copy(question_type = type))
                                        expanded = false
                                    }
                                )
                            }
                        }
                    }
                }
                
                Column(modifier = Modifier.weight(1f)) {
                    Text(
                        text = "Difficulty",
                        fontSize = 12.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                    var expanded by remember { mutableStateOf(false) }
                    ExposedDropdownMenuBox(
                        expanded = expanded,
                        onExpandedChange = { expanded = !expanded }
                    ) {
                        OutlinedTextField(
                            value = section.difficulty_level.replaceFirstChar { it.uppercase() },
                            onValueChange = { },
                            readOnly = true,
                            modifier = Modifier
                                .fillMaxWidth()
                                .menuAnchor()
                        )
                        
                        ExposedDropdownMenu(
                            expanded = expanded,
                            onDismissRequest = { expanded = false }
                        ) {
                            listOf("easy", "medium", "hard").forEach { difficulty ->
                                DropdownMenuItem(
                                    text = { Text(difficulty.replaceFirstChar { it.uppercase() }) },
                                    onClick = {
                                        onUpdate(section.copy(difficulty_level = difficulty))
                                        expanded = false
                                    }
                                )
                            }
                        }
                    }
                }
            }
            
            Spacer(modifier = Modifier.height(12.dp))
            
            Row(
                modifier = Modifier.fillMaxWidth(),
                horizontalArrangement = Arrangement.spacedBy(12.dp)
            ) {
                Column(modifier = Modifier.weight(1f)) {
                    Text(
                        text = "Number of Questions",
                        fontSize = 12.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                    OutlinedTextField(
                        value = section.number_of_questions.toString(),
                        onValueChange = { 
                            it.toIntOrNull()?.let { value ->
                                onUpdate(section.copy(number_of_questions = value))
                            }
                        },
                        modifier = Modifier.fillMaxWidth()
                    )
                }
                
                Column(modifier = Modifier.weight(1f)) {
                    Text(
                        text = "Marks per Question",
                        fontSize = 12.sp,
                        color = MaterialTheme.colorScheme.onSurfaceVariant
                    )
                    OutlinedTextField(
                        value = section.marks_per_question.toString(),
                        onValueChange = { 
                            it.toIntOrNull()?.let { value ->
                                onUpdate(section.copy(marks_per_question = value))
                            }
                        },
                        modifier = Modifier.fillMaxWidth()
                    )
                }
            }
            
            Spacer(modifier = Modifier.height(12.dp))
            
            OutlinedTextField(
                value = section.instructions,
                onValueChange = { onUpdate(section.copy(instructions = it)) },
                label = { Text("Instructions") },
                modifier = Modifier.fillMaxWidth()
            )
        }
    }
}

@Composable
fun AddSectionDialog(
    onDismiss: () -> Unit,
    onAdd: (Section) -> Unit
) {
    var sectionName by remember { mutableStateOf("") }
    var questionType by remember { mutableStateOf("short_answer") }
    var numberOfQuestions by remember { mutableStateOf(2) }
    var marksPerQuestion by remember { mutableStateOf(10) }
    var difficultyLevel by remember { mutableStateOf("easy") }
    var instructions by remember { mutableStateOf("Answer all questions") }

    AlertDialog(
        onDismissRequest = onDismiss,
        title = { Text("Add New Section") },
        text = {
            Column {
                OutlinedTextField(
                    value = sectionName,
                    onValueChange = { sectionName = it },
                    label = { Text("Section Name") },
                    modifier = Modifier.fillMaxWidth()
                )
                
                Spacer(modifier = Modifier.height(8.dp))
                
                Row(
                    modifier = Modifier.fillMaxWidth(),
                    horizontalArrangement = Arrangement.spacedBy(8.dp)
                ) {
                    OutlinedTextField(
                        value = numberOfQuestions.toString(),
                        onValueChange = { numberOfQuestions = it.toIntOrNull() ?: 2 },
                        label = { Text("Questions") },
                        modifier = Modifier.weight(1f)
                    )
                    
                    OutlinedTextField(
                        value = marksPerQuestion.toString(),
                        onValueChange = { marksPerQuestion = it.toIntOrNull() ?: 10 },
                        label = { Text("Marks") },
                        modifier = Modifier.weight(1f)
                    )
                }
            }
        },
        confirmButton = {
            TextButton(
                onClick = {
                    if (sectionName.isNotEmpty()) {
                        onAdd(
                            Section(
                                section_name = sectionName,
                                question_type = questionType,
                                number_of_questions = numberOfQuestions,
                                marks_per_question = marksPerQuestion,
                                difficulty_level = difficultyLevel,
                                instructions = instructions
                            )
                        )
                    }
                }
            ) {
                Text("Add")
            }
        },
        dismissButton = {
            TextButton(onClick = onDismiss) {
                Text("Cancel")
            }
        }
    )
}

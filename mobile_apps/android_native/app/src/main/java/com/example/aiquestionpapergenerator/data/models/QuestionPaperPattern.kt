package com.example.aiquestionpapergenerator.data.models

data class QuestionPaperPattern(
    val subjectName: String,
    val courseCode: String,
    val totalMarks: Int,
    val duration: String,
    val sections: List<Section>,
    val generalInstructions: String = "All questions are compulsory. Use blue or black ink only."
)

data class Section(
    val sectionName: String,
    val questionType: QuestionType,
    val numberOfQuestions: Int,
    val marksPerQuestion: Int,
    val difficultyLevel: DifficultyLevel,
    val instructions: String = ""
)

enum class QuestionType {
    SHORT_ANSWER,
    LONG_ANSWER,
    MULTIPLE_CHOICE,
    TRUE_FALSE,
    FILL_IN_BLANKS,
    ESSAY
}

enum class DifficultyLevel {
    EASY,
    MEDIUM,
    HARD
}

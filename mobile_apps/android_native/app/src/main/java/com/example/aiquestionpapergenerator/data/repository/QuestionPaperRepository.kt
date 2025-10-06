package com.example.aiquestionpapergenerator.data.repository

import com.example.aiquestionpapergenerator.data.api.ApiService
import com.example.aiquestionpapergenerator.data.models.QuestionPaperPattern
import okhttp3.MultipartBody
import okhttp3.RequestBody.Companion.asRequestBody
import java.io.File

class QuestionPaperRepository(
    private val apiService: ApiService
) {
    
    suspend fun healthCheck(): Result<Map<String, String>> {
        return try {
            val response = apiService.healthCheck()
            if (response.isSuccessful) {
                Result.success(response.body() ?: emptyMap())
            } else {
                Result.failure(Exception("Health check failed: ${response.code()}"))
            }
        } catch (e: Exception) {
            Result.failure(e)
        }
    }
    
    suspend fun uploadSyllabus(file: File): Result<Map<String, Any>> {
        return try {
            val requestFile = file.asRequestBody("application/octet-stream".toMediaType())
            val body = MultipartBody.Part.createFormData("file", file.name, requestFile)
            
            val response = apiService.uploadSyllabus(body)
            if (response.isSuccessful) {
                Result.success(response.body() ?: emptyMap())
            } else {
                Result.failure(Exception("Upload failed: ${response.code()}"))
            }
        } catch (e: Exception) {
            Result.failure(e)
        }
    }
    
    suspend fun definePattern(pattern: QuestionPaperPattern): Result<Map<String, Any>> {
        return try {
            val response = apiService.definePattern(pattern)
            if (response.isSuccessful) {
                Result.success(response.body() ?: emptyMap())
            } else {
                Result.failure(Exception("Pattern definition failed: ${response.code()}"))
            }
        } catch (e: Exception) {
            Result.failure(e)
        }
    }
    
    suspend fun generateQuestionPaper(
        syllabusContent: String,
        pattern: QuestionPaperPattern,
        subjectName: String,
        courseCode: String,
        duration: String
    ): Result<Map<String, Any>> {
        return try {
            val request = GenerateRequest(
                syllabusContent = syllabusContent,
                pattern = pattern,
                subjectName = subjectName,
                courseCode = courseCode,
                duration = duration
            )
            
            val response = apiService.generateQuestionPaper(request)
            if (response.isSuccessful) {
                Result.success(response.body() ?: emptyMap())
            } else {
                Result.failure(Exception("Generation failed: ${response.code()}"))
            }
        } catch (e: Exception) {
            Result.failure(e)
        }
    }
    
    suspend fun downloadDocument(filename: String): Result<ResponseBody> {
        return try {
            val response = apiService.downloadDocument(filename)
            if (response.isSuccessful) {
                Result.success(response.body() ?: throw Exception("Empty response"))
            } else {
                Result.failure(Exception("Download failed: ${response.code()}"))
            }
        } catch (e: Exception) {
            Result.failure(e)
        }
    }
    
    suspend fun getSuggestedModels(): Result<Map<String, Any>> {
        return try {
            val response = apiService.getSuggestedModels()
            if (response.isSuccessful) {
                Result.success(response.body() ?: emptyMap())
            } else {
                Result.failure(Exception("Failed to get models: ${response.code()}"))
            }
        } catch (e: Exception) {
            Result.failure(e)
        }
    }
}

data class GenerateRequest(
    val syllabusContent: String,
    val pattern: QuestionPaperPattern,
    val subjectName: String,
    val courseCode: String,
    val duration: String,
    val additionalRequirements: String? = null
)

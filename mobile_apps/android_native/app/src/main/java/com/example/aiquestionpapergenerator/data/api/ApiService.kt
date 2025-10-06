package com.example.aiquestionpapergenerator.data.api

import com.example.aiquestionpapergenerator.data.models.QuestionPaperPattern
import okhttp3.MultipartBody
import okhttp3.ResponseBody
import retrofit2.Response
import retrofit2.http.*

interface ApiService {
    
    @GET("health")
    suspend fun healthCheck(): Response<Map<String, String>>
    
    @Multipart
    @POST("upload-syllabus")
    suspend fun uploadSyllabus(
        @Part file: MultipartBody.Part
    ): Response<Map<String, Any>>
    
    @POST("define-pattern")
    suspend fun definePattern(
        @Body pattern: QuestionPaperPattern
    ): Response<Map<String, Any>>
    
    @POST("generate-question-paper")
    suspend fun generateQuestionPaper(
        @Body request: GenerateRequest
    ): Response<Map<String, Any>>
    
    @GET("download/{filename}")
    suspend fun downloadDocument(
        @Path("filename") filename: String
    ): Response<ResponseBody>
    
    @GET("suggested-nlp-models")
    suspend fun getSuggestedModels(): Response<Map<String, Any>>
}

data class GenerateRequest(
    val syllabusContent: String,
    val pattern: QuestionPaperPattern,
    val subjectName: String,
    val courseCode: String,
    val duration: String,
    val additionalRequirements: String? = null
)

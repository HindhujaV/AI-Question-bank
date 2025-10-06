import axios from 'axios';

// Update this to your computer's IP address
const BASE_URL = 'http://192.168.1.4:8000';

// Create axios instance
const api = axios.create({
  baseURL: BASE_URL,
  timeout: 30000, // 30 seconds timeout
  headers: {
    'Content-Type': 'application/json',
  },
});

// API Service class
class ApiService {
  // Health check
  async healthCheck() {
    try {
      const response = await api.get('/health');
      return {success: true, data: response.data};
    } catch (error) {
      return {success: false, message: 'Server is not available'};
    }
  }

  // Upload syllabus file
  async uploadSyllabus(formData: FormData) {
    try {
      const response = await api.post('/upload-syllabus', formData, {
        headers: {
          'Content-Type': 'multipart/form-data',
        },
      });
      return {success: true, data: response.data};
    } catch (error: any) {
      return {
        success: false,
        message: error.response?.data?.detail || 'Upload failed',
      };
    }
  }

  // Define question paper pattern
  async definePattern(pattern: any) {
    try {
      const response = await api.post('/define-pattern', pattern);
      return {success: true, data: response.data};
    } catch (error: any) {
      return {
        success: false,
        message: error.response?.data?.detail || 'Pattern definition failed',
      };
    }
  }

  // Generate question paper
  async generateQuestionPaper(request: any) {
    try {
      const response = await api.post('/generate-question-paper', request);
      return {success: true, data: response.data};
    } catch (error: any) {
      return {
        success: false,
        message: error.response?.data?.detail || 'Generation failed',
      };
    }
  }

  // Download generated document
  async downloadDocument(filename: string) {
    try {
      const response = await api.get(`/download/${filename}`, {
        responseType: 'blob',
      });
      return {success: true, data: response.data};
    } catch (error: any) {
      return {
        success: false,
        message: error.response?.data?.detail || 'Download failed',
      };
    }
  }

  // Get suggested NLP models
  async getSuggestedModels() {
    try {
      const response = await api.get('/suggested-nlp-models');
      return {success: true, data: response.data};
    } catch (error: any) {
      return {
        success: false,
        message: error.response?.data?.detail || 'Failed to get models',
      };
    }
  }
}

// Create instance
const apiService = new ApiService();

// Export individual functions for easier use
export const uploadSyllabus = (formData: FormData) =>
  apiService.uploadSyllabus(formData);

export const definePattern = (pattern: any) =>
  apiService.definePattern(pattern);

export const generateQuestionPaper = (request: any) =>
  apiService.generateQuestionPaper(request);

export const downloadDocument = (filename: string) =>
  apiService.downloadDocument(filename);

export const getSuggestedModels = () => apiService.getSuggestedModels();

export const healthCheck = () => apiService.healthCheck();

export default apiService;
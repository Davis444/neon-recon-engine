export interface UrlSubmission {
  url: string;
}

export interface UrlProcessingResult {
  success: boolean;
  message: string;
  data?: any; // Replace 'any' with a more specific type based on the expected data structure
}
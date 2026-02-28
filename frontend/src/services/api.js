import axios from 'axios';

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000/api/v1';

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// User endpoints
export const userAPI = {
  register: (data) => api.post('/user/register', data),
  onboard: (userId, data) => api.post(`/user/onboard/${userId}`, data),
  getProfile: (userId) => api.get(`/user/${userId}`),
};

// Itinerary endpoints
export const itineraryAPI = {
  generate: (userId, data) => api.post('/itinerary/generate', { user_id: userId, ...data }),
  getItinerary: (itineraryId) => api.get(`/itinerary/${itineraryId}`),
  getSuggestions: (itineraryId) => api.post(`/itinerary/${itineraryId}/suggestions`),
  save: (itineraryId) => api.post(`/itinerary/${itineraryId}/save`),
};

// Destination endpoints
export const destinationAPI = {
  getDestination: (destinationId) => api.get(`/destination/${destinationId}`),
  getPOIs: (destinationId, category) => 
    api.get(`/destination/poi/list/${destinationId}`, { params: { category } }),
  getHeatmap: (destinationId) => api.get(`/destination/${destinationId}/heatmap`),
  getVisitorForecast: (destinationId, days = 7) => 
    api.get(`/destination/${destinationId}/forecast`, { params: { days } }),
  logVisitorEvent: (destinationId, eventType, poiId, userId) =>
    api.post(`/destination/${destinationId}/visitor-event`, { event_type: eventType, poi_id: poiId, user_id: userId }),
};

// Feedback endpoints
export const feedbackAPI = {
  submitFeedback: (userId, data) => api.post('/feedback/', { user_id: userId, ...data }),
  getUserFeedback: (userId) => api.get(`/feedback/user/${userId}`),
  getItineraryFeedback: (itineraryId) => api.get(`/feedback/itinerary/${itineraryId}`),
};

export default api;

import { create } from 'zustand';

export const useAuthStore = create((set) => ({
  user: null,
  token: localStorage.getItem('token'),
  
  setUser: (user) => set({ user }),
  setToken: (token) => {
    localStorage.setItem('token', token);
    set({ token });
  },
  logout: () => {
    localStorage.removeItem('token');
    set({ user: null, token: null });
  },
}));

export const useItineraryStore = create((set) => ({
  currentItinerary: null,
  itineraries: [],
  
  setCurrentItinerary: (itinerary) => set({ currentItinerary: itinerary }),
  addItinerary: (itinerary) => set((state) => ({
    itineraries: [...state.itineraries, itinerary],
  })),
  updateItinerary: (itinerary) => set((state) => ({
    itineraries: state.itineraries.map((i) =>
      i.id === itinerary.id ? itinerary : i
    ),
  })),
}));

export const useDestinationStore = create((set) => ({
  selectedDestination: null,
  destinations: [],
  heatmap: null,
  
  setSelectedDestination: (destination) => set({ selectedDestination: destination }),
  setHeatmap: (heatmap) => set({ heatmap }),
  addDestination: (destination) => set((state) => ({
    destinations: [...state.destinations, destination],
  })),
}));

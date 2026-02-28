import React, { useState } from 'react';
import { BrowserRouter, Routes, Route, Navigate } from 'react-router-dom';
import Register from '../components/Register';
import Onboarding from '../components/Onboarding';
import ItineraryGenerator from '../components/ItineraryGenerator';
import DestinationDashboard from '../components/DestinationDashboard';
import FeedbackForm from '../components/FeedbackForm';
import { useAuthStore } from '../services/store';

function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-blue-50">
      <nav className="bg-white shadow-md">
        <div className="max-w-7xl mx-auto px-4 py-6">
          <div className="flex items-center justify-between">
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gradient-to-br from-green-500 to-blue-500 rounded-lg"></div>
              <h1 className="text-2xl font-bold text-gray-800">GreenPath</h1>
            </div>
            <p className="text-gray-600">AI-driven sustainable travel</p>
          </div>
        </div>
      </nav>

      <main className="max-w-7xl mx-auto px-4 py-16">
        <div className="text-center mb-12">
          <h2 className="text-4xl font-bold text-gray-800 mb-4">
            Travel Responsibly, Explore Deeply
          </h2>
          <p className="text-xl text-gray-600 max-w-2xl mx-auto">
            GreenPath personalizes your travel experiences while minimizing environmental impact and respecting local communities.
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-8 mb-12">
          <div className="bg-white p-8 rounded-lg shadow-lg">
            <div className="text-4xl mb-4">🌍</div>
            <h3 className="text-xl font-semibold mb-2">Authentic Experiences</h3>
            <p className="text-gray-600">Discover meaningful, personalized itineraries tailored to your interests and values.</p>
          </div>

          <div className="bg-white p-8 rounded-lg shadow-lg">
            <div className="text-4xl mb-4">♻️</div>
            <h3 className="text-xl font-semibold mb-2">Carbon Transparency</h3>
            <p className="text-gray-600">See the real environmental cost of each activity and make informed choices.</p>
          </div>

          <div className="bg-white p-8 rounded-lg shadow-lg">
            <div className="text-4xl mb-4">🏛️</div>
            <h3 className="text-xl font-semibold mb-2">Heritage Protection</h3>
            <p className="text-gray-600">Help preserve cultural sites through smart visitor management and sustainable practices.</p>
          </div>
        </div>

        <div className="bg-green-600 text-white p-12 rounded-lg shadow-lg text-center">
          <h3 className="text-3xl font-bold mb-4">Ready to Travel Better?</h3>
          <button className="bg-white text-green-600 px-8 py-3 rounded-lg font-semibold hover:bg-gray-100 transition">
            Get Started
          </button>
        </div>
      </main>

      <footer className="bg-gray-800 text-white py-8 mt-16">
        <div className="max-w-7xl mx-auto px-4 text-center">
          <p>&copy; 2024 GreenPath. Sustainable travel for a better world.</p>
        </div>
      </footer>
    </div>
  );
}

function App() {
  const [currentUser, setCurrentUser] = useState(null);
  const [isOnboarding, setIsOnboarding] = useState(false);

  const handleRegisterSuccess = (user) => {
    setCurrentUser(user);
    setIsOnboarding(true);
  };

  const handleOnboardingComplete = () => {
    setIsOnboarding(false);
  };

  if (currentUser && isOnboarding) {
    return (
      <Onboarding
        userId={currentUser.id}
        onComplete={handleOnboardingComplete}
      />
    );
  }

  if (currentUser) {
    return (
      <div className="min-h-screen bg-gradient-to-br from-green-50 to-blue-50">
        <nav className="bg-white shadow-md">
          <div className="max-w-7xl mx-auto px-4 py-4 flex items-center justify-between">
            <h1 className="text-2xl font-bold text-green-600">GreenPath</h1>
            <div className="flex items-center gap-4">
              <span className="text-gray-700">Welcome, {currentUser.full_name || currentUser.username}</span>
              <button
                onClick={() => setCurrentUser(null)}
                className="px-4 py-2 bg-red-600 text-white rounded-lg hover:bg-red-700 transition"
              >
                Logout
              </button>
            </div>
          </div>
        </nav>

        <main className="max-w-7xl mx-auto px-4 py-12">
          <div className="grid grid-cols-1 lg:grid-cols-2 gap-8">
            <div>
              <ItineraryGenerator userId={currentUser.id} onComplete={handleOnboardingComplete} />
            </div>
            <div>
              <DestinationDashboard destinationId={1} />
            </div>
          </div>

          <div className="mt-12">
            <FeedbackForm userId={currentUser.id} itineraryId={1} />
          </div>
        </main>
      </div>
    );
  }

  return (
    <div className="space-y-8">
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/register" element={<Register onSuccess={handleRegisterSuccess} />} />
      </Routes>

      <div className="fixed bottom-4 right-4">
        <a href="/register" className="bg-green-600 text-white px-6 py-3 rounded-lg shadow-lg hover:bg-green-700 transition">
          Get Started
        </a>
      </div>
    </div>
  );
}

export default function AppWrapper() {
  return (
    <BrowserRouter>
      <App />
    </BrowserRouter>
  );
}

import React, { useState } from 'react';
import { userAPI } from '../services/api';

export default function Onboarding({ userId, onComplete }) {
  const [formData, setFormData] = useState({
    interests: [],
    pace: 'moderate',
    sustainability_priority: 5,
    budget_min: null,
    budget_max: null,
    accessibility_needs: '',
  });
  const [loading, setLoading] = useState(false);

  const interestOptions = [
    'history', 'nature', 'food', 'art', 'adventure', 'culture', 'shopping', 'nightlife'
  ];

  const handleInterestToggle = (interest) => {
    setFormData({
      ...formData,
      interests: formData.interests.includes(interest)
        ? formData.interests.filter((i) => i !== interest)
        : [...formData.interests, interest],
    });
  };

  const handleChange = (e) => {
    const { name, value, type } = e.target;
    setFormData({
      ...formData,
      [name]: type === 'number' ? parseFloat(value) : value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      await userAPI.onboard(userId, formData);
      onComplete();
    } catch (err) {
      console.error('Onboarding failed:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-green-50 to-blue-50 py-12">
      <div className="max-w-2xl mx-auto bg-white p-8 rounded-lg shadow-lg">
        <h1 className="text-3xl font-bold text-green-600 mb-8">Personalize Your Travel</h1>

        <form onSubmit={handleSubmit} className="space-y-8">
          {/* Interests */}
          <div>
            <h2 className="text-lg font-semibold mb-4">What interests you?</h2>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
              {interestOptions.map((interest) => (
                <button
                  key={interest}
                  type="button"
                  onClick={() => handleInterestToggle(interest)}
                  className={`px-4 py-2 rounded-lg font-medium transition ${
                    formData.interests.includes(interest)
                      ? 'bg-green-600 text-white'
                      : 'bg-gray-100 text-gray-700 hover:bg-gray-200'
                  }`}
                >
                  {interest.charAt(0).toUpperCase() + interest.slice(1)}
                </button>
              ))}
            </div>
          </div>

          {/* Travel Pace */}
          <div>
            <h2 className="text-lg font-semibold mb-4">Travel Pace</h2>
            <select
              name="pace"
              value={formData.pace}
              onChange={handleChange}
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 outline-none"
            >
              <option value="slow">Slow (explore deeply)</option>
              <option value="moderate">Moderate (balanced)</option>
              <option value="fast">Fast (hit highlights)</option>
            </select>
          </div>

          {/* Sustainability Priority */}
          <div>
            <h2 className="text-lg font-semibold mb-4">
              Sustainability Priority: {formData.sustainability_priority}/10
            </h2>
            <input
              type="range"
              name="sustainability_priority"
              min="1"
              max="10"
              value={formData.sustainability_priority}
              onChange={handleChange}
              className="w-full h-2 bg-gray-200 rounded-lg appearance-none cursor-pointer"
            />
            <p className="text-gray-600 text-sm mt-2">
              {formData.sustainability_priority > 7
                ? 'Eco-conscious explorer'
                : formData.sustainability_priority > 4
                ? 'Balanced traveler'
                : 'Experience-focused'}
            </p>
          </div>

          {/* Budget */}
          <div className="grid grid-cols-2 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Min Budget ($)
              </label>
              <input
                type="number"
                name="budget_min"
                value={formData.budget_min || ''}
                onChange={handleChange}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 outline-none"
                placeholder="500"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-2">
                Max Budget ($)
              </label>
              <input
                type="number"
                name="budget_max"
                value={formData.budget_max || ''}
                onChange={handleChange}
                className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 outline-none"
                placeholder="3000"
              />
            </div>
          </div>

          {/* Accessibility */}
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-2">
              Accessibility Needs (optional)
            </label>
            <textarea
              name="accessibility_needs"
              value={formData.accessibility_needs}
              onChange={handleChange}
              placeholder="Any mobility, visual, or hearing considerations..."
              className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 outline-none"
              rows="3"
            />
          </div>

          <button
            type="submit"
            disabled={loading || formData.interests.length === 0}
            className="w-full bg-green-600 text-white py-3 rounded-lg font-semibold hover:bg-green-700 disabled:bg-gray-400 transition"
          >
            {loading ? 'Saving Preferences...' : 'Complete Onboarding'}
          </button>
        </form>
      </div>
    </div>
  );
}

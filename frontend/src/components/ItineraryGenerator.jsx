import React, { useState, useEffect } from 'react';
import { itineraryAPI, destinationAPI } from '../services/api';

export default function ItineraryGenerator({ userId, destination, onComplete }) {
  const [formData, setFormData] = useState({
    destination_id: destination?.id || null,
    duration_days: 3,
    start_date: new Date().toISOString().split('T')[0],
    avoid_crowds: true,
    carbon_optimized: true,
  });

  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState('');

  const handleChange = (e) => {
    const { name, type, value, checked } = e.target;
    setFormData({
      ...formData,
      [name]: type === 'checkbox' ? checked : type === 'number' ? parseInt(value) : value,
    });
  };

  const handleGenerateItinerary = async (e) => {
    e.preventDefault();
    setLoading(true);
    setError('');

    try {
      const response = await itineraryAPI.generate(userId, formData);
      setResult(response.data);
    } catch (err) {
      setError(err.response?.data?.detail || 'Failed to generate itinerary');
    } finally {
      setLoading(false);
    }
  };

  if (result) {
    return (
      <div className="bg-white p-8 rounded-lg shadow-lg">
        <h2 className="text-2xl font-bold text-green-600 mb-6">{result.title}</h2>

        <div className="grid grid-cols-3 gap-4 mb-8">
          <div className="bg-green-50 p-4 rounded-lg">
            <p className="text-gray-600 text-sm">Carbon Estimate</p>
            <p className="text-2xl font-bold text-green-600">{result.total_carbon_estimate} kg CO₂</p>
          </div>
          <div className="bg-blue-50 p-4 rounded-lg">
            <p className="text-gray-600 text-sm">Sustainability Score</p>
            <p className="text-2xl font-bold text-blue-600">{result.sustainability_score}/100</p>
          </div>
          <div className="bg-purple-50 p-4 rounded-lg">
            <p className="text-gray-600 text-sm">Budget Estimate</p>
            <p className="text-2xl font-bold text-purple-600">${result.budget_estimate}</p>
          </div>
        </div>

        <div className="space-y-4 mb-8">
          <h3 className="text-lg font-semibold">Suggested Activities</h3>
          {result.activities && result.activities.map((activity, idx) => (
            <div key={idx} className="border border-gray-200 rounded-lg p-4">
              <p className="font-medium">Day {activity.day_number} - {activity.scheduled_time}</p>
              <p className="text-gray-600">Carbon: {activity.carbon_cost} kg | Cost: ${activity.cost_estimate || 'Free'}</p>
            </div>
          ))}
        </div>

        <div className="flex gap-4">
          <button
            onClick={() => setResult(null)}
            className="flex-1 px-6 py-2 border border-gray-300 rounded-lg hover:bg-gray-50 transition"
          >
            Generate New
          </button>
          <button
            onClick={() => onComplete(result)}
            className="flex-1 px-6 py-2 bg-green-600 text-white rounded-lg hover:bg-green-700 transition"
          >
            Use This Itinerary
          </button>
        </div>
      </div>
    );
  }

  return (
    <div className="bg-white p-8 rounded-lg shadow-lg max-w-lg">
      <h2 className="text-2xl font-bold text-green-600 mb-6">Generate Your Itinerary</h2>

      {error && (
        <div className="bg-red-50 border border-red-200 text-red-700 p-3 rounded mb-4">
          {error}
        </div>
      )}

      <form onSubmit={handleGenerateItinerary} className="space-y-4">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Duration (days)
          </label>
          <input
            type="number"
            name="duration_days"
            min="1"
            max="30"
            value={formData.duration_days}
            onChange={handleChange}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg"
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Start Date
          </label>
          <input
            type="date"
            name="start_date"
            value={formData.start_date}
            onChange={handleChange}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg"
          />
        </div>

        <div className="space-y-2">
          <label className="flex items-center gap-2">
            <input
              type="checkbox"
              name="avoid_crowds"
              checked={formData.avoid_crowds}
              onChange={handleChange}
              className="w-4 h-4"
            />
            <span className="text-sm font-medium">Avoid crowds</span>
          </label>
          <label className="flex items-center gap-2">
            <input
              type="checkbox"
              name="carbon_optimized"
              checked={formData.carbon_optimized}
              onChange={handleChange}
              className="w-4 h-4"
            />
            <span className="text-sm font-medium">Minimize carbon footprint</span>
          </label>
        </div>

        <button
          type="submit"
          disabled={loading}
          className="w-full bg-green-600 text-white py-2 rounded-lg font-semibold hover:bg-green-700 disabled:bg-gray-400 transition"
        >
          {loading ? 'Generating...' : 'Generate Itinerary'}
        </button>
      </form>
    </div>
  );
}

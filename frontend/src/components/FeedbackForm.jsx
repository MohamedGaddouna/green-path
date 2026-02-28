import React, { useState } from 'react';
import { feedbackAPI } from '../services/api';

export default function FeedbackForm({ userId, itineraryId, onSubmit }) {
  const [formData, setFormData] = useState({
    rating: 5,
    carbon_acceptable: 'neutral',
    would_recommend: 'yes',
    comments: '',
  });
  const [loading, setLoading] = useState(false);
  const [success, setSuccess] = useState(false);

  const handleChange = (e) => {
    const { name, value, type } = e.target;
    setFormData({
      ...formData,
      [name]: type === 'number' ? parseInt(value) : value,
    });
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      await feedbackAPI.submitFeedback(userId, {
        itinerary_id: itineraryId,
        ...formData,
      });
      setSuccess(true);
      if (onSubmit) onSubmit();
      setTimeout(() => setSuccess(false), 3000);
    } catch (err) {
      console.error('Feedback submission failed:', err);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white p-6 rounded-lg shadow-lg max-w-lg">
      <h2 className="text-2xl font-bold text-gray-800 mb-6">Share Your Experience</h2>

      {success && (
        <div className="bg-green-50 border border-green-200 text-green-700 p-3 rounded mb-4">
          Thank you for your feedback!
        </div>
      )}

      <form onSubmit={handleSubmit} className="space-y-4">
        {/* Rating */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Overall Rating: {formData.rating}/5
          </label>
          <input
            type="range"
            name="rating"
            min="1"
            max="5"
            value={formData.rating}
            onChange={handleChange}
            className="w-full h-2 bg-gray-200 rounded-lg"
          />
        </div>

        {/* Carbon Acceptable */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Was the carbon footprint acceptable?
          </label>
          <div className="grid grid-cols-3 gap-2">
            {['yes', 'neutral', 'no'].map((option) => (
              <button
                key={option}
                type="button"
                onClick={() => setFormData({ ...formData, carbon_acceptable: option })}
                className={`px-4 py-2 rounded-lg font-medium transition ${
                  formData.carbon_acceptable === option
                    ? 'bg-green-600 text-white'
                    : 'bg-gray-100'
                }`}
              >
                {option.charAt(0).toUpperCase() + option.slice(1)}
              </button>
            ))}
          </div>
        </div>

        {/* Recommendation */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Would you recommend this itinerary?
          </label>
          <select
            name="would_recommend"
            value={formData.would_recommend}
            onChange={handleChange}
            className="w-full px-4 py-2 border border-gray-300 rounded-lg"
          >
            <option value="yes">Yes, definitely</option>
            <option value="no">No, not really</option>
          </select>
        </div>

        {/* Comments */}
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-2">
            Additional Comments (optional)
          </label>
          <textarea
            name="comments"
            value={formData.comments}
            onChange={handleChange}
            placeholder="Tell us what you loved or what could be improved..."
            className="w-full px-4 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-green-500 outline-none"
            rows="4"
          />
        </div>

        <button
          type="submit"
          disabled={loading}
          className="w-full bg-green-600 text-white py-2 rounded-lg font-semibold hover:bg-green-700 disabled:bg-gray-400 transition"
        >
          {loading ? 'Submitting...' : 'Submit Feedback'}
        </button>
      </form>
    </div>
  );
}

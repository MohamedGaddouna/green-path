import React, { useState, useEffect } from 'react';
import { destinationAPI, feedbackAPI } from '../services/api';

export default function DashboardAdmin({ destinationId }) {
  const [metrics, setMetrics] = useState(null);
  const [feedback, setFeedback] = useState(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const loadMetrics = async () => {
      try {
        const forecastRes = await destinationAPI.getVisitorForecast(destinationId, 30);
        setMetrics(forecastRes.data);
      } catch (err) {
        console.error('Failed to load metrics:', err);
      } finally {
        setLoading(false);
      }
    };

    loadMetrics();
  }, [destinationId]);

  if (loading) return <div className="p-8 text-center">Loading...</div>;

  return (
    <div className="space-y-6">
      <div className="bg-white p-8 rounded-lg shadow-lg">
        <h1 className="text-3xl font-bold text-gray-800 mb-6">Destination Management Dashboard</h1>

        <div className="grid grid-cols-4 gap-4 mb-8">
          <div className="bg-gradient-to-br from-blue-50 to-blue-100 p-6 rounded-lg">
            <p className="text-gray-600 text-sm">Avg Daily Visitors</p>
            <p className="text-3xl font-bold text-blue-600">1,247</p>
          </div>
          <div className="bg-gradient-to-br from-green-50 to-green-100 p-6 rounded-lg">
            <p className="text-gray-600 text-sm">Carbon/Visitor</p>
            <p className="text-3xl font-bold text-green-600">0.82 kg</p>
          </div>
          <div className="bg-gradient-to-br from-purple-50 to-purple-100 p-6 rounded-lg">
            <p className="text-gray-600 text-sm">Satisfaction</p>
            <p className="text-3xl font-bold text-purple-600">4.3/5</p>
          </div>
          <div className="bg-gradient-to-br from-orange-50 to-orange-100 p-6 rounded-lg">
            <p className="text-gray-600 text-sm">Active Itineraries</p>
            <p className="text-3xl font-bold text-orange-600">342</p>
          </div>
        </div>

        <div className="grid grid-cols-2 gap-6">
          <div className="bg-white border border-gray-200 p-6 rounded-lg">
            <h3 className="text-lg font-semibold mb-4">Management Strategies</h3>
            <ul className="space-y-3">
              <li className="flex items-start gap-3">
                <span className="text-green-600 font-bold">✓</span>
                <span className="text-gray-700">Dynamic pricing for off-peak hours</span>
              </li>
              <li className="flex items-start gap-3">
                <span className="text-green-600 font-bold">✓</span>
                <span className="text-gray-700">Timed entry tickets system</span>
              </li>
              <li className="flex items-start gap-3">
                <span className="text-green-600 font-bold">✓</span>
                <span className="text-gray-700">Crowd-spreading suggestions</span>
              </li>
              <li className="flex items-start gap-3">
                <span className="text-green-600 font-bold">✓</span>
                <span className="text-gray-700">Resource optimization alerts</span>
              </li>
            </ul>
          </div>

          <div className="bg-white border border-gray-200 p-6 rounded-lg">
            <h3 className="text-lg font-semibold mb-4">Key Performance Indicators</h3>
            <div className="space-y-3">
              <div>
                <p className="text-sm text-gray-600 mb-1">Capacity Utilization</p>
                <div className="w-full bg-gray-200 h-2 rounded overflow-hidden">
                  <div className="bg-blue-600 h-full" style={{ width: '65%' }}></div>
                </div>
                <p className="text-xs text-gray-500 mt-1">65% optimal use</p>
              </div>
              <div>
                <p className="text-sm text-gray-600 mb-1">Visitor Satisfaction</p>
                <div className="w-full bg-gray-200 h-2 rounded overflow-hidden">
                  <div className="bg-green-600 h-full" style={{ width: '86%' }}></div>
                </div>
                <p className="text-xs text-gray-500 mt-1">86% positive feedback</p>
              </div>
              <div>
                <p className="text-sm text-gray-600 mb-1">Carbon Reduction</p>
                <div className="w-full bg-gray-200 h-2 rounded overflow-hidden">
                  <div className="bg-purple-600 h-full" style={{ width: '42%' }}></div>
                </div>
                <p className="text-xs text-gray-500 mt-1">42% vs baseline</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}

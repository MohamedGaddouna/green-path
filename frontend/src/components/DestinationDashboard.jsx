import React, { useState, useEffect } from 'react';
import { destinationAPI } from '../services/api';

export default function DestinationDashboard({ destinationId }) {
  const [destination, setDestination] = useState(null);
  const [heatmap, setHeatmap] = useState(null);
  const [forecast, setForecast] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const loadData = async () => {
      try {
        const [destRes, heatRes, forecastRes] = await Promise.all([
          destinationAPI.getDestination(destinationId),
          destinationAPI.getHeatmap(destinationId),
          destinationAPI.getVisitorForecast(destinationId, 7),
        ]);
        
        setDestination(destRes.data);
        setHeatmap(heatRes.data);
        setForecast(forecastRes.data);
      } catch (err) {
        setError('Failed to load destination data');
      } finally {
        setLoading(false);
      }
    };

    loadData();
  }, [destinationId]);

  if (loading) return <div className="p-8 text-center">Loading...</div>;
  if (error) return <div className="p-8 text-center text-red-600">{error}</div>;

  return (
    <div className="space-y-6">
      {/* Destination Header */}
      <div className="bg-white p-8 rounded-lg shadow-lg">
        <h1 className="text-3xl font-bold text-gray-800 mb-2">{destination?.name}</h1>
        <p className="text-gray-600 mb-4">{destination?.country}, {destination?.region}</p>
        <p className="text-gray-700">{destination?.description}</p>
      </div>

      {/* Real-time Heatmap */}
      <div className="grid grid-cols-3 gap-4">
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold mb-2">Current Visitors</h3>
          <p className="text-3xl font-bold text-green-600">{heatmap?.total_visitors}</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow">
          <h3 className="text-lg font-semibold mb-2">Occupancy</h3>
          <p className="text-3xl font-bold text-blue-600">{heatmap?.current_occupancy_percent}%</p>
        </div>
        <div className={`bg-white p-6 rounded-lg shadow`}>
          <h3 className="text-lg font-semibold mb-2">Crowding Level</h3>
          <p className={`text-2xl font-bold uppercase ${
            heatmap?.crowding_level === 'low' ? 'text-green-600' :
            heatmap?.crowding_level === 'medium' ? 'text-yellow-600' :
            'text-red-600'
          }`}>
            {heatmap?.crowding_level}
          </p>
        </div>
      </div>

      {/* Hourly Distribution Chart */}
      <div className="bg-white p-6 rounded-lg shadow">
        <h3 className="text-lg font-semibold mb-4">24-Hour Visitor Distribution</h3>
        <div className="flex items-end gap-2 h-56">
          {heatmap?.hourly_visitors && heatmap.hourly_visitors.map((count, hour) => {
            const maxCount = Math.max(...heatmap.hourly_visitors);
            const height = (count / maxCount) * 100;
            return (
              <div
                key={hour}
                title={`${hour}:00 - ${count} visitors`}
                className="flex-1 bg-gradient-to-t from-green-500 to-green-300 rounded-t cursor-pointer hover:opacity-75 transition"
                style={{ height: `${height}%`, minHeight: '4px' }}
              />
            );
          })}
        </div>
        <div className="flex justify-between mt-2 text-xs text-gray-600">
          <span>00:00</span>
          <span>12:00</span>
          <span>23:00</span>
        </div>
      </div>

      {/* Forecast */}
      <div className="bg-white p-6 rounded-lg shadow">
        <h3 className="text-lg font-semibold mb-4">7-Day Forecast</h3>
        <div className="space-y-3">
          {forecast?.predicted_visitors && forecast.predicted_visitors.map((visitors, idx) => (
            <div key={idx} className="flex items-center justify-between p-3 bg-gray-50 rounded">
              <span className="font-medium">Day {idx + 1}</span>
              <div className="flex gap-4 flex-1 ml-6">
                <div className="flex-1 bg-gray-200 h-6 rounded flex items-center overflow-hidden">
                  <div
                    className="bg-green-500 h-full"
                    style={{
                      width: `${(visitors / destination.daily_capacity) * 100}%`,
                    }}
                  />
                </div>
                <span className="text-sm text-gray-600 w-16 text-right">{visitors} visitors</span>
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Soft Controls Recommendations */}
      <div className="bg-blue-50 border border-blue-200 p-6 rounded-lg">
        <h3 className="text-lg font-semibold mb-4 text-blue-900">Management Recommendations</h3>
        <ul className="space-y-2">
          {forecast?.soft_controls && forecast.soft_controls.map((control, idx) => (
            <li key={idx} className="flex items-start gap-3 text-blue-900">
              <span className="text-blue-600 font-bold mt-1">→</span>
              <span>{control}</span>
            </li>
          ))}
        </ul>
      </div>
    </div>
  );
}

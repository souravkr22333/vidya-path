"use client";

import React from "react";

interface CareerResultsProps {
  results: {
    recommended_stream: string;
    confidence_percentage: number;
    stream_scores: {
      PCM: number;
      PCB: number;
      COMMERCE: number;
      ARTS: number;
    };
    section_breakdown: {
      aptitude: number;
      interest: number;
      personality: number;
    };
    strengths: string[];
    suggestions: string[];
  };
}

const STREAM_NAMES: { [key: string]: string } = {
  PCM: "Science (PCM)",
  PCB: "Science (PCB)",
  COMMERCE: "Commerce",
  ARTS: "Arts",
};

const STREAM_COLORS: { [key: string]: string } = {
  PCM: "from-blue-500 to-cyan-500",
  PCB: "from-green-500 to-emerald-500",
  COMMERCE: "from-yellow-500 to-orange-500",
  ARTS: "from-purple-500 to-pink-500",
};

export default function CareerResults({ results }: CareerResultsProps) {
  const {
    recommended_stream,
    confidence_percentage,
    stream_scores,
    section_breakdown,
    strengths,
    suggestions,
  } = results;

  // Sort streams by score
  const sortedStreams = Object.entries(stream_scores).sort(
    ([, a], [, b]) => b - a,
  );

  const maxScore = Math.max(...Object.values(stream_scores));

  return (
    <div className="max-w-4xl mx-auto p-6">
      {/* Main Recommendation */}
      <div className="bg-gradient-to-r from-indigo-600 to-purple-600 rounded-2xl p-8 text-white mb-8 shadow-xl">
        <h2 className="text-3xl font-bold mb-4">Recommended Stream</h2>
        <div className="flex items-center gap-6">
          <div className="text-6xl">🎯</div>
          <div>
            <h3 className="text-4xl font-bold">
              {STREAM_NAMES[recommended_stream] || recommended_stream}
            </h3>
            <p className="text-xl opacity-90 mt-2">
              {confidence_percentage}% Match
            </p>
          </div>
        </div>
      </div>

      {/* Stream Scores Comparison */}
      <div className="bg-white rounded-2xl p-6 mb-8 shadow-lg">
        <h3 className="text-2xl font-bold text-gray-800 mb-6">
          Stream Comparison
        </h3>
        <div className="space-y-4">
          {sortedStreams.map(([stream, score], index) => (
            <div key={stream} className="relative">
              <div className="flex justify-between items-center mb-2">
                <span className="font-semibold text-gray-700">
                  {index === 0 && (
                    <span className="text-green-500 mr-2">★</span>
                  )}
                  {STREAM_NAMES[stream]}
                </span>
                <span className="text-gray-600">
                  {Math.round((score / maxScore) * 100)}%
                </span>
              </div>
              <div className="h-4 bg-gray-200 rounded-full overflow-hidden">
                <div
                  className={`h-full bg-gradient-to-r ${STREAM_COLORS[stream]} transition-all duration-500`}
                  style={{ width: `${(score / maxScore) * 100}%` }}
                />
              </div>
            </div>
          ))}
        </div>
      </div>

      {/* Assessment Breakdown */}
      <div className="grid md:grid-cols-3 gap-6 mb-8">
        <div className="bg-white rounded-2xl p-6 shadow-lg">
          <div className="text-4xl mb-4">🧠</div>
          <h4 className="font-bold text-gray-800 mb-2">Aptitude</h4>
          <p className="text-3xl font-bold text-blue-600">
            {Math.round(section_breakdown.aptitude)}
          </p>
          <p className="text-sm text-gray-500 mt-1">Score</p>
        </div>
        <div className="bg-white rounded-2xl p-6 shadow-lg">
          <div className="text-4xl mb-4">💡</div>
          <h4 className="font-bold text-gray-800 mb-2">Interests</h4>
          <p className="text-3xl font-bold text-green-600">
            {Math.round(section_breakdown.interest)}
          </p>
          <p className="text-sm text-gray-500 mt-1">Score</p>
        </div>
        <div className="bg-white rounded-2xl p-6 shadow-lg">
          <div className="text-4xl mb-4">👤</div>
          <h4 className="font-bold text-gray-800 mb-2">Personality</h4>
          <p className="text-3xl font-bold text-purple-600">
            {Math.round(section_breakdown.personality)}
          </p>
          <p className="text-sm text-gray-500 mt-1">Score</p>
        </div>
      </div>

      {/* Strengths */}
      <div className="bg-white rounded-2xl p-6 mb-8 shadow-lg">
        <h3 className="text-2xl font-bold text-gray-800 mb-4">
          Your Strengths ✨
        </h3>
        <ul className="space-y-3">
          {strengths.map((strength, index) => (
            <li key={index} className="flex items-start gap-3">
              <span className="text-green-500 mt-1">✓</span>
              <span className="text-gray-700">{strength}</span>
            </li>
          ))}
        </ul>
      </div>

      {/* Suggestions */}
      <div className="bg-gradient-to-br from-gray-50 to-gray-100 rounded-2xl p-6 shadow-lg">
        <h3 className="text-2xl font-bold text-gray-800 mb-4">
          Career Suggestions 💼
        </h3>
        <ul className="space-y-4">
          {suggestions.map((suggestion, index) => (
            <li key={index} className="flex items-start gap-3">
              <span className="text-indigo-600 font-bold mt-1">
                {index + 1}.
              </span>
              <span className="text-gray-700">{suggestion}</span>
            </li>
          ))}
        </ul>
      </div>

      {/* Disclaimer */}
      <p className="text-center text-gray-500 text-sm mt-8">
        Note: This assessment is for informational purposes only. Please consult
        with career counselors and consider your personal preferences before
        making decisions.
      </p>
    </div>
  );
}

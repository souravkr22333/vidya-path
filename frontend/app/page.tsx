"use client";

import React, { useState, useEffect, lazy, Suspense } from "react";
import Link from "next/link";
import { useAuth } from "./context/AuthContext";

const Class12_student = lazy(
  () => import("./components/Class12_studentdashboard.jsx"),
);
const Collegestudentdashboard = lazy(
  () => import("./components/collegestudentdashboard.jsx"),
);
const Dashboard = lazy(() => import("./components/dashboard.jsx"));

const API_URL = process.env.NEXT_PUBLIC_API_URL || "http://localhost:8000";

interface CareerResult {
  recommended_stream: string;
  confidence_percentage: number;
  stream_scores: {
    PCM: number;
    PCB: number;
    COMMERCE: number;
    ARTS: number;
  };
}

const Home = () => {
  const { isAuthenticated, user, token } = useAuth();
  const [careerResult, setCareerResult] = useState<CareerResult | null>(null);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    fetchCareerResult();
  }, [isAuthenticated, token]);

  const fetchCareerResult = async () => {
    setLoading(true);
    try {
      if (isAuthenticated && token && user?.role === "class_12") {
        // For authenticated users, fetch from user-result endpoint
        const response = await fetch(`${API_URL}/api/career/user-result/`, {
          headers: {
            Authorization: `Token ${token}`,
            "Content-Type": "application/json",
          },
        });
        if (response.ok) {
          const data = await response.json();
          setCareerResult(data);
        } else {
          // Try localStorage as fallback
          const savedSessionId = localStorage.getItem("career_session_id");
          if (savedSessionId) {
            await fetchBySessionId(parseInt(savedSessionId, 10));
          }
        }
      } else {
        // For non-authenticated users, use localStorage
        const savedSessionId = localStorage.getItem("career_session_id");
        if (savedSessionId) {
          await fetchBySessionId(parseInt(savedSessionId, 10));
        }
      }
    } catch (error) {
      console.error("Error fetching career result:", error);
      // Fallback to localStorage
      const savedSessionId = localStorage.getItem("career_session_id");
      if (savedSessionId && !isAuthenticated) {
        await fetchBySessionId(parseInt(savedSessionId, 10));
      }
    }
    setLoading(false);
  };

  const fetchBySessionId = async (sessionId: number) => {
    try {
      const response = await fetch(
        `${API_URL}/api/career/latest/${sessionId}/`,
      );
      if (response.ok) {
        const data = await response.json();
        setCareerResult(data);
      } else {
        localStorage.removeItem("career_session_id");
      }
    } catch (error) {
      console.error("Error fetching career result by session ID:", error);
    }
  };

  return (
    <header>
      {/* Career Assessment Result Banner */}
      {isAuthenticated ? (
        <>
          {user?.role === "class_12" && careerResult ? (
            <Suspense fallback={<div>Loading ...</div>}>
              <Class12_student careerResult={careerResult} />
            </Suspense>
          ) : (
            <Suspense fallback={<div>Loading ...</div>}>
              <Collegestudentdashboard />
            </Suspense>
          )}
        </>
      ) : (
        <>
          <Suspense fallback={<div>Loading ...</div>}>
            <Dashboard />
          </Suspense>
        </>
      )}
    </header>
  );
};

export default Home;

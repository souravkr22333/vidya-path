'use client';

import React from 'react';
import RegisterForm from '../RegisterForm';

const RegisterPage: React.FC = () => {
  const handleSwitchToLogin = () => {
    // This will be handled by navigation
    window.location.href = '/login';
  };

  return <RegisterForm onSwitchToLogin={handleSwitchToLogin} />;
};

export default RegisterPage;

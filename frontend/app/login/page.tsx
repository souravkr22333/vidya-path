'use client';

import React from 'react';
import LoginForm from '../LoginForm';

const LoginPage: React.FC = () => {
  const handleSwitchToRegister = () => {
    // This will be handled by navigation
    window.location.href = '/register';
  };

  return <LoginForm onSwitchToRegister={handleSwitchToRegister} />;
};

export default LoginPage;

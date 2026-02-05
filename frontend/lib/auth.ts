// Authentication utilities for the Todo application

import { User } from '@/types';

// Get the current user from local storage
export const getCurrentUser = (): User | null => {
  if (typeof window === 'undefined') {
    return null;
  }

  const userStr = localStorage.getItem('current-user');
  if (!userStr) {
    return null;
  }

  try {
    return JSON.parse(userStr);
  } catch (error) {
    console.error('Error parsing user data from localStorage:', error);
    return null;
  }
};

// Set the current user in local storage
export const setCurrentUser = (user: User): void => {
  if (typeof window !== 'undefined') {
    localStorage.setItem('current-user', JSON.stringify(user));
  }
};

// Remove the current user from local storage
export const removeCurrentUser = (): void => {
  if (typeof window !== 'undefined') {
    localStorage.removeItem('current-user');
  }
};

// Get the auth token from local storage
export const getAuthToken = (): string | null => {
  if (typeof window === 'undefined') {
    return null;
  }

  return localStorage.getItem('auth-token');
};

// Set the auth token in local storage
export const setAuthToken = (token: string): void => {
  if (typeof window !== 'undefined') {
    localStorage.setItem('auth-token', token);
  }
};

// Remove the auth token from local storage
export const removeAuthToken = (): void => {
  if (typeof window !== 'undefined') {
    localStorage.removeItem('auth-token');
  }
};

// Check if the user is authenticated
export const isAuthenticated = (): boolean => {
  return !!getAuthToken();
};

// Clear all authentication data
export const clearAuthData = (): void => {
  removeAuthToken();
  removeCurrentUser();
};
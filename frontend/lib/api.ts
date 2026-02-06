// Centralized API client for the Todo application

import { Task, CreateTaskRequest, UpdateTaskRequest, LoginCredentials, RegisterCredentials, User } from '@/types';

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000/api';

// Generic request handler
async function request<T>(endpoint: string, options: RequestInit = {}): Promise<T> {
  const url = `${API_BASE_URL}${endpoint}`;

  const config: RequestInit = {
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
    ...options,
  };

  // Add auth token if available (except for auth endpoints)
  if (!endpoint.includes('/auth/') && typeof window !== 'undefined') {
    const token = localStorage.getItem('auth-token');
    if (token) {
      config.headers = {
        ...config.headers,
        'Authorization': `Bearer ${token}`,
      };
    }
  }

  const response = await fetch(url, config);

  if (!response.ok) {
    const errorData = await response.json().catch(() => ({}));
    throw new Error(errorData.message || `HTTP error! status: ${response.status}`);
  }

  // Handle responses that don't have JSON content (like DELETE)
  if (response.status === 204 || response.headers.get('content-length') === '0') {
    return {} as T;
  }

  return response.json();
}

// Authentication API functions
export const authApi = {
  login: (credentials: LoginCredentials): Promise<{ token: string; user: User }> => {
    return request('/auth/login', {
      method: 'POST',
      body: JSON.stringify(credentials),
    });
  },

  register: (credentials: RegisterCredentials): Promise<{ token: string; user: User }> => {
    return request('/auth/register', {
      method: 'POST',
      body: JSON.stringify(credentials),
    });
  },

  logout: (): Promise<void> => {
    if (typeof window !== 'undefined') {
      localStorage.removeItem('auth-token');
    }
    return Promise.resolve();
  },
};

// Task API functions
export const taskApi = {
  getAll: (): Promise<Task[]> => {
    return request('/tasks');
  },

  getById: (id: number | string): Promise<Task> => {
    return request(`/tasks/${id}`);
  },

  create: (taskData: CreateTaskRequest): Promise<Task> => {
    return request('/tasks', {
      method: 'POST',
      body: JSON.stringify(taskData),
    });
  },

  update: (id: number | string, taskData: UpdateTaskRequest): Promise<Task> => {
    return request(`/tasks/${id}`, {
      method: 'PUT',
      body: JSON.stringify(taskData),
    });
  },

  delete: (id: number | string): Promise<{ success: boolean }> => {
    return request(`/tasks/${id}`, {
      method: 'DELETE',
    });
  },
};
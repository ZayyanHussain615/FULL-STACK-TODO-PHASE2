// Types related to authentication

export interface User {
  id: number;
  name: string;
  email: string;
  created_at: string;
}

// Session interface is not directly used in the current API
// The login/register endpoints return token and user directly

export interface LoginCredentials {
  email: string;
  password: string;
}

export interface RegisterCredentials {
  name: string;
  email: string;
  password: string;
}
import { z } from 'zod';

const RegisterResponseSchema = z.object({
  id: z.string(),
  email: z.string(),
});

export type RegisterResponse = z.infer<typeof RegisterResponseSchema>;

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';

export const register = async (email: string, password: string): Promise<RegisterResponse> => {
  const response = await fetch(`${API_BASE_URL}/api/v1/auth/register`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ email, password }),
  });

  if (!response.ok) {
    const errorData = await response.json();
    throw new Error(errorData.detail || 'Registration failed.');
  }

  const data = await response.json();

  const validation = RegisterResponseSchema.safeParse(data);
  if (!validation.success) {
    console.error('API Validation Error:', validation.error);
    throw new Error('Invalid response from server.');
  }

  return validation.data;
};

const LoginResponseSchema = z.object({
  access_token: z.string(),
  token_type: z.literal('bearer'),
});

export type LoginResponse = z.infer<typeof LoginResponseSchema>;

export const login = async (email: string, password: string): Promise<LoginResponse> => {
  const response = await fetch(`${API_BASE_URL}/api/v1/auth/login`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/x-www-form-urlencoded' },
    body: new URLSearchParams({
      username: email,
      password: password,
    }),
  });

  if (!response.ok) {
    throw new Error('Authentication failed.');
  }

  const data = await response.json();

  const validation = LoginResponseSchema.safeParse(data);
  if (!validation.success) {
    console.error('API Validation Error:', validation.error);
    throw new Error('Invalid response from server.');
  }

  return validation.data;
};

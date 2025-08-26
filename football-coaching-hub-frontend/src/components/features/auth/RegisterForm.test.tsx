import React from 'react';
import { render, screen, fireEvent, waitFor } from '@testing-library/react';
import '@testing-library/jest-dom';
import { RegisterForm } from './RegisterForm';
import * as authService from '@/services/auth.service';

jest.mock('@/services/auth.service');

jest.mock('next/navigation', () => ({
  useRouter: () => ({
    push: jest.fn(),
  }),
}));

describe('RegisterForm', () => {
  it('should render email and password fields', () => {
    render(<RegisterForm />);
    expect(screen.getByLabelText(/email/i)).toBeInTheDocument();
    expect(screen.getByLabelText(/password/i)).toBeInTheDocument();
  });

  it('should call the register service on submission', async () => {
    const mockedRegister = authService.register as jest.Mock;
    mockedRegister.mockResolvedValue({ id: '123', email: 'test@example.com' });

    render(<RegisterForm />);

    fireEvent.change(screen.getByLabelText(/email/i), { target: { value: 'test@example.com' } });
    fireEvent.change(screen.getByLabelText(/password/i), { target: { value: 'password123' } });
    fireEvent.click(screen.getByRole('button', { name: /register/i }));

    await waitFor(() => {
      expect(mockedRegister).toHaveBeenCalledWith('test@example.com', 'password123');
    });
  });
});

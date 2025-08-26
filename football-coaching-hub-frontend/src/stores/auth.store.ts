import { create } from 'zustand';

interface AuthState {
  user: { id: string; email: string } | null;
  token: string | null;
  status: 'idle' | 'loading' | 'authenticated' | 'unauthenticated';
}

interface AuthActions {
  login: (data: { user: AuthState['user']; token: string }) => void;
  logout: () => void;
  setLoading: () => void;
}

const useAuthStore = create<AuthState & AuthActions>((set) => ({
  user: null,
  token: null,
  status: 'idle',

  setLoading: () => set({ status: 'loading' }),
  login: (data) => set({ user: data.user, token: data.token, status: 'authenticated' }),
  logout: () => set({ user: null, token: null, status: 'unauthenticated' }),
}));

export default useAuthStore;

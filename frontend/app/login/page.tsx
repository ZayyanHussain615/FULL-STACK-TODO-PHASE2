'use client';

import { useRouter } from 'next/navigation';
import LoginForm from '@/components/auth/login-form';

export default function LoginPage() {
  const router = useRouter();

  const handleLoginSuccess = () => {
    router.push('/dashboard');
  };

  return (
    <LoginForm onLoginSuccess={handleLoginSuccess} />
  );
}
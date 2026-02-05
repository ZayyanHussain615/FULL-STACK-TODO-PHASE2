'use client';

import { useRouter } from 'next/navigation';
import SignupForm from '@/components/auth/signup-form';

export default function SignupPage() {
  const router = useRouter();

  const handleRegisterSuccess = () => {
    router.push('/dashboard');
  };

  return (
    <SignupForm onRegisterSuccess={handleRegisterSuccess} />
  );
}
'use client';

import { Button } from '@/components/ui/button';
import Link from 'next/link';

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-elegant flex flex-col justify-center py-12 sm:px-6 lg:px-8">
      <div className="mt-8 sm:mx-auto sm:w-full sm:max-w-md">
        <div className="decorative-box py-8 px-4 shadow-lg sm:rounded-lg sm:px-10">
          <div className="text-center">
            <h1 className="text-2xl font-bold text-gray-900 italic-font">Todo Application</h1>
            <p className="mt-2 text-sm text-gray-600 italic-font">
              An elegant todo app with authentication
            </p>
          </div>

          <div className="mt-6">
            <div className="space-y-4">
              <a href="/login" className="block w-full">
                <div className="bg-gradient-to-r from-blue-500 to-purple-600 p-0.5 rounded-md">
                  <div className="bg-white w-full py-2 px-4 rounded-md text-center font-bold text-gray-900 hover:bg-gray-50 transition-colors cursor-pointer">
                    Sign in to your account
                  </div>
                </div>
              </a>

              <a href="/signup" className="block w-full">
                <div className="bg-gradient-to-r from-green-500 to-teal-600 p-0.5 rounded-md">
                  <div className="bg-white w-full py-2 px-4 rounded-md text-center font-bold text-gray-900 hover:bg-gray-50 transition-colors cursor-pointer">
                    Create a new account
                  </div>
                </div>
              </a>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
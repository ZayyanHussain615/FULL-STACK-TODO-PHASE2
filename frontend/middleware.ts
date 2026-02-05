import { NextRequest, NextResponse } from 'next/server';

// Protect routes that start with /dashboard
export function middleware(request: NextRequest) {
  // If user is not authenticated and trying to access protected routes
  if (request.nextUrl.pathname.startsWith('/dashboard')) {
    const token = request.cookies.get('auth-token')?.value;

    // In a real implementation, you would verify the token with your auth provider
    // For now, we'll just check if a token exists in localStorage (which is client-side only)
    // So this is just a placeholder - the actual check will happen on the client side

    // For demo purposes, allowing access (actual auth check happens client-side)
    // A real implementation would call your auth provider's server-side verification
  }

  return NextResponse.next();
}

// Apply middleware to protected routes
export const config = {
  matcher: ['/dashboard/:path*', '/dashboard'],
};
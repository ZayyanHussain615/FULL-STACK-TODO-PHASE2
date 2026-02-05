# Frontend Quickstart Guide: Todo Application

## Prerequisites
- Node.js 18+ installed
- npm or yarn package manager
- Git for version control

## Setup Instructions

### 1. Clone and Initialize
```bash
# Clone the repository
git clone <repository-url>
cd <repository-directory>

# Navigate to frontend directory
cd frontend

# Install dependencies
npm install
```

### 2. Environment Configuration
Create a `.env.local` file in the frontend directory:
```env
NEXT_PUBLIC_BASE_URL=http://localhost:3000
NEXT_PUBLIC_API_URL=http://localhost:8000/api
NEXTAUTH_URL=http://localhost:3000
```

### 3. Run Development Server
```bash
npm run dev
```

The application will be available at http://localhost:3000

## Key Commands
- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run linter
- `npm run type-check` - Run TypeScript type checking

## Project Structure Reference
- `/app` - Next.js App Router pages and layouts
- `/components` - Reusable UI components
- `/lib` - Utility functions and API client
- `/hooks` - Custom React hooks
- `/types` - TypeScript type definitions

## Development Workflow
1. Create a new branch for your feature: `git checkout -b feature-name`
2. Develop your feature following the component architecture
3. Test changes locally
4. Commit changes with conventional commit messages
5. Push branch and create a pull request
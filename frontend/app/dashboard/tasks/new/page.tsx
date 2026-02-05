'use client';

import { useRouter } from 'next/navigation';
import { TaskForm } from '@/components/tasks/task-form';

export default function NewTaskPage() {
  const router = useRouter();

  const handleSuccess = () => {
    router.push('/dashboard');
    router.refresh(); // Refresh to update task list
  };

  const handleCancel = () => {
    router.push('/dashboard');
  };

  return (
    <div className="max-w-2xl mx-auto">
      <div className="bg-white p-6 rounded-lg shadow">
        <h1 className="text-2xl font-bold mb-6">Create New Task</h1>

        <TaskForm onSuccess={handleSuccess} onCancel={handleCancel} />
      </div>
    </div>
  );
}
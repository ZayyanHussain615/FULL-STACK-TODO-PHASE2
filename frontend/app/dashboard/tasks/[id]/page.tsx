'use client';

import { useRouter, useParams } from 'next/navigation';
import { useEffect, useState } from 'react';
import useSWR from 'swr';
import { taskApi } from '@/lib/api';
import { Task } from '@/types';
import { TaskForm } from '@/components/tasks/task-form';

// Fetcher function for SWR
const fetcher = (id: string) => taskApi.getById(id);

export default function TaskDetailPage() {
  const router = useRouter();
  const params = useParams();
  const taskId = params.id as string;

  const { data: task, error, isLoading } = useSWR<Task>(taskId, fetcher);
  const [isDeleting, setIsDeleting] = useState(false);

  useEffect(() => {
    if (error) {
      console.error('Error loading task:', error);
    }
  }, [error]);

  if (isLoading) {
    return <div>Loading task...</div>;
  }

  if (error) {
    return <div>Error loading task: {(error as Error).message}</div>;
  }

  if (!task) {
    return <div>Task not found</div>;
  }

  const handleSuccess = () => {
    router.push('/dashboard');
    router.refresh(); // Refresh to update task list
  };

  const handleCancel = () => {
    router.push('/dashboard');
  };

  const handleDelete = async () => {
    if (isDeleting) return;

    if (!window.confirm('Are you sure you want to delete this task? This action cannot be undone.')) {
      return;
    }

    setIsDeleting(true);
    try {
      await taskApi.delete(task.id);
      router.push('/dashboard');
    } catch (error) {
      console.error('Error deleting task:', error);
    } finally {
      setIsDeleting(false);
    }
  };

  return (
    <div className="max-w-2xl mx-auto">
      <div className="bg-white p-6 rounded-lg shadow">
        <h1 className="text-2xl font-bold mb-6">Edit Task</h1>

        <TaskForm task={task} onSuccess={handleSuccess} onCancel={handleCancel} />

        <div className="mt-6 pt-6 border-t">
          <button
            onClick={handleDelete}
            disabled={isDeleting}
            className={`px-4 py-2 rounded-md text-white ${
              isDeleting
                ? 'bg-red-400 cursor-not-allowed'
                : 'bg-red-600 hover:bg-red-700'
            }`}
          >
            {isDeleting ? 'Deleting...' : 'Delete Task'}
          </button>
        </div>
      </div>
    </div>
  );
}
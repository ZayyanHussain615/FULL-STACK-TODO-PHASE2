'use client';

import { useState } from 'react';
import { useForm } from 'react-hook-form';
import { zodResolver } from '@hookform/resolvers/zod';
import { z } from 'zod';
import { Task, CreateTaskRequest, UpdateTaskRequest } from '@/types';
import { taskApi } from '@/lib/api';

import { Button } from '@/components/ui/button';
import { Input } from '@/components/ui/input';
import { Textarea } from '@/components/ui/textarea';

// Define validation schema using Zod
const taskSchema = z.object({
  title: z.string().min(1, 'Title is required').max(255, 'Title is too long'),
  description: z.string().max(1000, 'Description is too long').optional(),
});

type TaskFormData = z.infer<typeof taskSchema>;

interface TaskFormProps {
  task?: Task;
  onSuccess?: () => void;
  onCancel?: () => void;
}

export function TaskForm({ task, onSuccess, onCancel }: TaskFormProps) {
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const {
    register,
    handleSubmit,
    formState: { errors },
    reset,
  } = useForm<TaskFormData>({
    resolver: zodResolver(taskSchema),
    defaultValues: {
      title: task?.title || '',
      description: task?.description || '',
    },
  });

  const onSubmit = async (data: TaskFormData) => {
    setIsLoading(true);
    setError(null);

    try {
      if (task) {
        // Update existing task
        const updateData: UpdateTaskRequest = {
          title: data.title,
          description: data.description,
        };
        await taskApi.update(task.id, updateData);
      } else {
        // Create new task
        const createData: CreateTaskRequest = {
          title: data.title,
          description: data.description,
        };
        await taskApi.create(createData);
      }

      onSuccess?.();
      reset(); // Reset form after success
    } catch (err: any) {
      setError(err.message || 'An error occurred while saving the task');
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <form onSubmit={handleSubmit(onSubmit)} className="space-y-6">
      {error && (
        <div className="rounded-md bg-red-50 p-4">
          <div className="text-sm text-red-700">{error}</div>
        </div>
      )}

      <div>
        <label htmlFor="title" className="block text-sm font-medium text-gray-700">
          Title *
        </label>
        <div className="mt-1">
          <Input
            id="title"
            {...register('title')}
            className={`block w-full ${errors.title ? 'border-red-500' : ''}`}
            placeholder="Enter task title"
          />
          {errors.title && (
            <p className="mt-1 text-sm text-red-600">{errors.title.message}</p>
          )}
        </div>
      </div>

      <div>
        <label htmlFor="description" className="block text-sm font-medium text-gray-700">
          Description
        </label>
        <div className="mt-1">
          <Textarea
            id="description"
            {...register('description')}
            className={`block w-full ${errors.description ? 'border-red-500' : ''}`}
            placeholder="Enter task description (optional)"
            rows={4}
          />
          {errors.description && (
            <p className="mt-1 text-sm text-red-600">{errors.description.message}</p>
          )}
        </div>
      </div>

      <div className="flex space-x-3">
        <Button type="submit" disabled={isLoading}>
          {isLoading ? (task ? 'Updating...' : 'Creating...') : task ? 'Update Task' : 'Create Task'}
        </Button>

        {onCancel && (
          <Button type="button" variant="outline" onClick={onCancel}>
            Cancel
          </Button>
        )}
      </div>
    </form>
  );
}
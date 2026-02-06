'use client';

import { useState, useEffect } from 'react';
import useSWR from 'swr';
import { taskApi } from '@/lib/api';
import { Task, FilterOption, SortOption } from '@/types';
import { TaskCard } from '@/components/tasks/task-card';
import { Skeleton } from '@/components/ui/skeleton';
import { Button } from '@/components/ui/button';
import { FilterDropdown } from '@/components/tasks/filter-dropdown';
import { SortDropdown } from '@/components/tasks/sort-dropdown';
import Link from 'next/link';

// Fetcher function for SWR
const fetcher = () => taskApi.getAll();

export default function DashboardPage() {
  const { data: tasks, error, mutate } = useSWR<Task[]>('tasks', fetcher);
  const [filter, setFilter] = useState<FilterOption>('all');
  const [sort, setSort] = useState<SortOption>('date-created');

  if (error) {
    return <div>Failed to load tasks</div>;
  }

  if (!tasks) {
    return (
      <div className="space-y-4">
        <div className="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
          <h1 className="text-2xl font-bold">My Tasks</h1>
          <Link href="/dashboard/tasks/new">
            <Button>Create Task</Button>
          </Link>
        </div>

        {/* Loading skeletons */}
        {[...Array(5)].map((_, i) => (
          <Skeleton key={i} className="h-20 w-full" />
        ))}
      </div>
    );
  }

  // Filter tasks based on selection
  const filteredTasks = tasks.filter(task => {
    if (filter === 'completed') return task.completed;
    if (filter === 'pending') return !task.completed;
    return true; // 'all'
  });

  // Sort tasks based on selection
  const sortedTasks = [...filteredTasks].sort((a, b) => {
    if (sort === 'date-created') {
      return new Date(b.created_at).getTime() - new Date(a.created_at).getTime(); // Newest first
    } else {
      return a.title.localeCompare(b.title); // Alphabetical
    }
  });

  return (
    <div className="space-y-6">
      <div className="flex flex-col sm:flex-row sm:justify-between sm:items-center gap-4">
        <h1 className="text-2xl font-bold">My Tasks</h1>
        <Link href="/dashboard/tasks/new">
          <Button>Create Task</Button>
        </Link>
      </div>

      {/* Task summary section */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="bg-white p-4 rounded-lg shadow">
          <h3 className="text-lg font-medium">Total Tasks</h3>
          <p className="text-3xl font-bold">{tasks.length}</p>
        </div>
        <div className="bg-white p-4 rounded-lg shadow">
          <h3 className="text-lg font-medium">Completed</h3>
          <p className="text-3xl font-bold text-green-600">
            {tasks.filter(t => t.completed).length}
          </p>
        </div>
        <div className="bg-white p-4 rounded-lg shadow">
          <h3 className="text-lg font-medium">Pending</h3>
          <p className="text-3xl font-bold text-yellow-600">
            {tasks.filter(t => !t.completed).length}
          </p>
        </div>
      </div>

      {/* Filter and Sort controls */}
      <div className="flex flex-col sm:flex-row gap-4">
        <div className="flex-1">
          <label className="block text-sm font-medium text-gray-700 mb-1">Filter</label>
          <FilterDropdown
            currentFilter={filter}
            onFilterChange={setFilter}
          />
        </div>
        <div className="flex-1">
          <label className="block text-sm font-medium text-gray-700 mb-1">Sort</label>
          <SortDropdown
            currentSort={sort}
            onSortChange={setSort}
          />
        </div>
      </div>

      {/* Task list */}
      <div className="space-y-4">
        {sortedTasks.length === 0 ? (
          <div className="text-center py-8">
            <p className="text-gray-500">No tasks found. Create your first task!</p>
            <Link href="/dashboard/tasks/new">
              <Button className="mt-4">Create Task</Button>
            </Link>
          </div>
        ) : (
          sortedTasks.map(task => (
            <TaskCard key={task.id} task={task} onUpdate={mutate} />
          ))
        )}
      </div>
    </div>
  );
}
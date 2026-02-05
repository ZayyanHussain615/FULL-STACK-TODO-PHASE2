import { Task } from '@/types';
import { TaskCard } from '@/components/tasks/task-card';

interface TaskListProps {
  tasks: Task[];
  onUpdate: () => void;
}

export function TaskList({ tasks, onUpdate }: TaskListProps) {
  return (
    <div className="space-y-4">
      {tasks.length === 0 ? (
        <div className="text-center py-8">
          <p className="text-gray-500">No tasks found. Create your first task!</p>
        </div>
      ) : (
        tasks.map(task => (
          <TaskCard key={task.id} task={task} onUpdate={onUpdate} />
        ))
      )}
    </div>
  );
}
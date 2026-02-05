import { cn } from '@/lib/utils';

interface SkeletonProps {
  className?: string;
  children?: React.ReactNode;
}

const Skeleton = ({ className, children }: SkeletonProps) => {
  return (
    <div
      className={cn("animate-pulse rounded-md bg-muted", className)}
      role="progressbar"
      aria-valuetext="Loading..."
    >
      {children}
    </div>
  );
};

export { Skeleton };
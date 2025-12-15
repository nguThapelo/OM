"use client";

import { useEffect } from "react";
import { AlertTriangle } from "lucide-react";

export default function DeleteConfirmModal({
  title,
  message,
  onConfirm,
  onCancel,
  isLoading,
}) {
  // Close on Escape key
  useEffect(() => {
    const handleEscape = (e) => {
      if (e.key === "Escape" && !isLoading) onCancel();
    };
    window.addEventListener("keydown", handleEscape);
    return () => window.removeEventListener("keydown", handleEscape);
  }, [onCancel, isLoading]);

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black bg-opacity-50 dark:bg-black dark:bg-opacity-70">
      <div className="bg-white dark:bg-[#1E1E1E] rounded-2xl shadow-2xl w-full max-w-md border border-[#E6E6E6] dark:border-[#333333]">
        {/* Icon */}
        <div className="flex justify-center pt-6">
          <div className="w-16 h-16 rounded-full bg-red-50 dark:bg-red-900/20 flex items-center justify-center">
            <AlertTriangle
              size={32}
              className="text-red-600 dark:text-red-400"
            />
          </div>
        </div>

        {/* Content */}
        <div className="p-6 text-center">
          <h2 className="text-xl font-bold text-black dark:text-white mb-2 font-sora">
            {title}
          </h2>
          <p className="text-sm text-[#6B7280] dark:text-[#9CA3AF] font-inter">
            {message}
          </p>
        </div>

        {/* Actions */}
        <div className="flex gap-3 p-6 pt-0">
          <button
            onClick={onCancel}
            disabled={isLoading}
            className="flex-1 px-5 py-3 rounded-lg border border-[#D1D5DB] dark:border-[#404040] text-[#374151] dark:text-[#D1D5DB] font-semibold transition-all duration-150 hover:bg-[#F9FAFB] dark:hover:bg-[#2A2A2A] active:scale-95 disabled:opacity-50 disabled:cursor-not-allowed font-inter"
          >
            Cancel
          </button>
          <button
            onClick={onConfirm}
            disabled={isLoading}
            className="flex-1 px-5 py-3 rounded-lg bg-red-600 dark:bg-red-500 text-white font-semibold transition-all duration-150 hover:bg-red-700 dark:hover:bg-red-600 active:scale-95 disabled:opacity-50 disabled:cursor-not-allowed font-inter"
          >
            {isLoading ? "Deleting..." : "Delete"}
          </button>
        </div>
      </div>
    </div>
  );
}

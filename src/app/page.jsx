"use client";

import { useState } from "react";
import { useQuery } from "@tanstack/react-query";
import { Database, Users, Palette } from "lucide-react";

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-[#F3F3F3] to-[#E5E5E5] dark:from-[#0A0A0A] dark:to-[#1A1A1A] p-4 md:p-8">
      <div className="max-w-5xl mx-auto">
        <div className="text-center mb-12 pt-12">
          <h1 className="text-4xl md:text-5xl font-bold text-black dark:text-white mb-4 font-sora">
            Admin Management System
          </h1>
          <p className="text-lg text-[#6F6F6F] dark:text-[#AAAAAA] font-opensans">
            Data is stored in memory and logged to the console
          </p>
        </div>

        <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
          <a
            href="/clients"
            className="bg-white dark:bg-[#1E1E1E] rounded-2xl border border-[#E6E6E6] dark:border-[#333333] p-8 transition-all duration-200 hover:scale-105 hover:shadow-xl active:scale-100"
          >
            <div className="flex justify-center mb-6">
              <div className="w-16 h-16 bg-gradient-to-br from-[#0EA5E9] to-[#06B6D4] rounded-2xl flex items-center justify-center">
                <Users size={32} className="text-white" />
              </div>
            </div>
            <h2 className="text-2xl font-bold text-black dark:text-white text-center mb-3 font-sora">
              Clients & Users
            </h2>
            <p className="text-sm text-[#6B7280] dark:text-[#9CA3AF] text-center font-inter">
              Manage clients with expandable user tables
            </p>
          </a>

          <a
            href="/users"
            className="bg-white dark:bg-[#1E1E1E] rounded-2xl border border-[#E6E6E6] dark:border-[#333333] p-8 transition-all duration-200 hover:scale-105 hover:shadow-xl active:scale-100"
          >
            <div className="flex justify-center mb-6">
              <div className="w-16 h-16 bg-gradient-to-br from-[#10B981] to-[#059669] rounded-2xl flex items-center justify-center">
                <Database size={32} className="text-white" />
              </div>
            </div>
            <h2 className="text-2xl font-bold text-black dark:text-white text-center mb-3 font-sora">
              Users
            </h2>
            <p className="text-sm text-[#6B7280] dark:text-[#9CA3AF] text-center font-inter">
              Full user management with roles
            </p>
          </a>

          <a
            href="/themes"
            className="bg-white dark:bg-[#1E1E1E] rounded-2xl border border-[#E6E6E6] dark:border-[#333333] p-8 transition-all duration-200 hover:scale-105 hover:shadow-xl active:scale-100"
          >
            <div className="flex justify-center mb-6">
              <div className="w-16 h-16 bg-gradient-to-br from-[#8B5CF6] to-[#6366F1] rounded-2xl flex items-center justify-center">
                <Palette size={32} className="text-white" />
              </div>
            </div>
            <h2 className="text-2xl font-bold text-black dark:text-white text-center mb-3 font-sora">
              Themes
            </h2>
            <p className="text-sm text-[#6B7280] dark:text-[#9CA3AF] text-center font-inter">
              Theme management with color pickers
            </p>
          </a>
        </div>

        <div className="mt-12 bg-white dark:bg-[#1E1E1E] rounded-2xl border border-[#E6E6E6] dark:border-[#333333] p-8">
          <h3 className="text-xl font-bold text-black dark:text-white mb-4 font-sora">
            📋 How It Works
          </h3>
          <ul className="space-y-3 text-[#6B7280] dark:text-[#9CA3AF] font-inter">
            <li className="flex items-start gap-3">
              <span className="text-[#10B981] mt-1">✓</span>
              <span>
                <strong>In-Memory Storage:</strong> All data is stored in server
                memory (resets on restart)
              </span>
            </li>
            <li className="flex items-start gap-3">
              <span className="text-[#10B981] mt-1">✓</span>
              <span>
                <strong>Console Logging:</strong> Open your browser console to
                see all API requests and responses
              </span>
            </li>
            <li className="flex items-start gap-3">
              <span className="text-[#10B981] mt-1">✓</span>
              <span>
                <strong>Form Validation:</strong> Built with react-hook-form +
                yup for robust validation
              </span>
            </li>
            <li className="flex items-start gap-3">
              <span className="text-[#10B981] mt-1">✓</span>
              <span>
                <strong>React Query:</strong> Optimized data fetching and
                caching with @tanstack/react-query
              </span>
            </li>
          </ul>
        </div>
      </div>
    </div>
  );
}




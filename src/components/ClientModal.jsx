"use client";

import { useEffect } from "react";
import { useForm } from "react-hook-form";
import { useMutation, useQueryClient } from "@tanstack/react-query";
import { X } from "lucide-react";
import * as yup from "yup";

const schema = yup.object().shape({
  name: yup
    .string()
    .required("Client name is required")
    .min(2, "Name must be at least 2 characters"),
  email: yup
    .string()
    .required("Email is required")
    .email("Invalid email format"),
  phone: yup
    .string()
    .required("Phone is required")
    .matches(
      /^[+]?[(]?[0-9]{1,4}[)]?[-\s.]?[(]?[0-9]{1,4}[)]?[-\s.]?[0-9]{1,9}$/,
      "Invalid phone number",
    ),
  address: yup
    .string()
    .required("Address is required")
    .min(5, "Address must be at least 5 characters"),
});

export default function ClientModal({ client, onClose }) {
  const queryClient = useQueryClient();
  const isEditing = !!client;

  const {
    register,
    handleSubmit,
    formState: { errors },
    setError,
  } = useForm({
    defaultValues: client || {
      name: "",
      email: "",
      phone: "",
      address: "",
    },
  });

  const mutation = useMutation({
    mutationFn: async (data) => {
      try {
        await schema.validate(data, { abortEarly: false });
      } catch (err) {
        if (err.inner) {
          err.inner.forEach((error) => {
            setError(error.path, { message: error.message });
          });
        }
        throw err;
      }

      const url = "/api/clients";
      const method = isEditing ? "PUT" : "POST";
      const body = isEditing ? { id: client.id, ...data } : data;

      const response = await fetch(url, {
        method,
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(body),
      });

      if (!response.ok) throw new Error("Failed to save client");
      return response.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries(["clients"]);
      onClose();
    },
    onError: (error) => {
      if (error.inner) return;
      console.error(error);
    },
  });

  const onSubmit = (data) => {
    mutation.mutate(data);
  };

  useEffect(() => {
    const handleEscape = (e) => {
      if (e.key === "Escape") onClose();
    };
    window.addEventListener("keydown", handleEscape);
    return () => window.removeEventListener("keydown", handleEscape);
  }, [onClose]);

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black bg-opacity-50 dark:bg-black dark:bg-opacity-70">
      <div className="bg-white dark:bg-[#1E1E1E] rounded-2xl shadow-2xl w-full max-w-md border border-[#E6E6E6] dark:border-[#333333] max-h-[90vh] overflow-y-auto">
        <div className="flex items-center justify-between p-6 border-b border-[#E6E6E6] dark:border-[#333333]">
          <h2 className="text-xl font-bold text-black dark:text-white font-sora">
            {isEditing ? "Edit Client" : "Add New Client"}
          </h2>
          <button
            onClick={onClose}
            className="p-2 hover:bg-[#F3F4F6] dark:hover:bg-[#374151] rounded-lg transition-colors"
          >
            <X size={20} className="text-[#6B7280] dark:text-[#9CA3AF]" />
          </button>
        </div>

        <form onSubmit={handleSubmit(onSubmit)} className="p-6 space-y-5">
          <div>
            <label className="block text-sm font-semibold text-[#374151] dark:text-[#D1D5DB] mb-2 font-inter">
              Client Name *
            </label>
            <input
              type="text"
              {...register("name")}
              className={`w-full px-4 py-3 rounded-lg border ${errors.name ? "border-red-500 dark:border-red-400" : "border-[#D1D5DB] dark:border-[#404040]"} bg-white dark:bg-[#262626] text-black dark:text-white placeholder-[#9CA3AF] dark:placeholder-[#6B7280] focus:outline-none focus:ring-2 focus:ring-[#0EA5E9] dark:focus:ring-[#38BDF8] transition-all font-inter`}
              placeholder="Enter client name"
            />
            {errors.name && (
              <p className="text-xs text-red-600 dark:text-red-400 mt-1">
                {errors.name.message}
              </p>
            )}
          </div>

          <div>
            <label className="block text-sm font-semibold text-[#374151] dark:text-[#D1D5DB] mb-2 font-inter">
              Email *
            </label>
            <input
              type="email"
              {...register("email")}
              className={`w-full px-4 py-3 rounded-lg border ${errors.email ? "border-red-500 dark:border-red-400" : "border-[#D1D5DB] dark:border-[#404040]"} bg-white dark:bg-[#262626] text-black dark:text-white placeholder-[#9CA3AF] dark:placeholder-[#6B7280] focus:outline-none focus:ring-2 focus:ring-[#0EA5E9] dark:focus:ring-[#38BDF8] transition-all font-inter`}
              placeholder="client@example.com"
            />
            {errors.email && (
              <p className="text-xs text-red-600 dark:text-red-400 mt-1">
                {errors.email.message}
              </p>
            )}
          </div>

          <div>
            <label className="block text-sm font-semibold text-[#374151] dark:text-[#D1D5DB] mb-2 font-inter">
              Phone *
            </label>
            <input
              type="tel"
              {...register("phone")}
              className={`w-full px-4 py-3 rounded-lg border ${errors.phone ? "border-red-500 dark:border-red-400" : "border-[#D1D5DB] dark:border-[#404040]"} bg-white dark:bg-[#262626] text-black dark:text-white placeholder-[#9CA3AF] dark:placeholder-[#6B7280] focus:outline-none focus:ring-2 focus:ring-[#0EA5E9] dark:focus:ring-[#38BDF8] transition-all font-inter`}
              placeholder="+1-555-0100"
            />
            {errors.phone && (
              <p className="text-xs text-red-600 dark:text-red-400 mt-1">
                {errors.phone.message}
              </p>
            )}
          </div>

          <div>
            <label className="block text-sm font-semibold text-[#374151] dark:text-[#D1D5DB] mb-2 font-inter">
              Address *
            </label>
            <textarea
              {...register("address")}
              rows={3}
              className={`w-full px-4 py-3 rounded-lg border ${errors.address ? "border-red-500 dark:border-red-400" : "border-[#D1D5DB] dark:border-[#404040]"} bg-white dark:bg-[#262626] text-black dark:text-white placeholder-[#9CA3AF] dark:placeholder-[#6B7280] focus:outline-none focus:ring-2 focus:ring-[#0EA5E9] dark:focus:ring-[#38BDF8] transition-all font-inter resize-none`}
              placeholder="123 Business Avenue, Suite 100"
            />
            {errors.address && (
              <p className="text-xs text-red-600 dark:text-red-400 mt-1">
                {errors.address.message}
              </p>
            )}
          </div>

          <div className="flex gap-3 pt-4">
            <button
              type="button"
              onClick={onClose}
              className="flex-1 px-5 py-3 rounded-lg border border-[#D1D5DB] dark:border-[#404040] text-[#374151] dark:text-[#D1D5DB] font-semibold transition-all duration-150 hover:bg-[#F9FAFB] dark:hover:bg-[#2A2A2A] active:scale-95 font-inter"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={mutation.isPending}
              className="flex-1 px-5 py-3 rounded-lg bg-gradient-to-b from-[#252525] to-[#0F0F0F] dark:from-[#FFFFFF] dark:to-[#E0E0E0] text-white dark:text-black font-semibold transition-all duration-150 hover:from-[#2d2d2d] hover:to-[#171717] dark:hover:from-[#F0F0F0] dark:hover:to-[#D0D0D0] active:scale-95 disabled:opacity-50 disabled:cursor-not-allowed font-inter"
            >
              {mutation.isPending
                ? "Saving..."
                : isEditing
                  ? "Update Client"
                  : "Create Client"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

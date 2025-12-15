"use client";

import { useState } from "react";
import { useQuery, useMutation, useQueryClient } from "@tanstack/react-query";
import { useForm } from "react-hook-form";
import {
  Plus,
  Edit2,
  Trash2,
  ChevronDown,
  ChevronRight,
  ArrowLeft,
  X,
  AlertTriangle,
} from "lucide-react";
import * as yup from "yup";

const clientSchema = yup.object({
  name: yup.string().required("Name is required").min(2),
  email: yup.string().required("Email is required").email("Invalid email"),
  phone: yup.string().required("Phone is required"),
  address: yup.string().required("Address is required").min(5),
});

function ClientModal({ client, onClose }) {
  const queryClient = useQueryClient();
  const {
    register,
    handleSubmit,
    formState: { errors },
    setError,
  } = useForm({
    defaultValues: client || { name: "", email: "", phone: "", address: "" },
  });

  const mutation = useMutation({
    mutationFn: async (data) => {
      try {
        await clientSchema.validate(data, { abortEarly: false });
      } catch (err) {
        err.inner?.forEach((e) => setError(e.path, { message: e.message }));
        throw err;
      }
      const res = await fetch("/api/clients", {
        method: client ? "PUT" : "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(client ? { id: client.id, ...data } : data),
      });
      if (!res.ok) throw new Error("Failed");
      return res.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries(["clients"]);
      onClose();
    },
  });

  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50">
      <div className="bg-white dark:bg-[#1E1E1E] rounded-2xl w-full max-w-md border border-[#E6E6E6] dark:border-[#333333]">
        <div className="flex items-center justify-between p-6 border-b border-[#E6E6E6] dark:border-[#333333]">
          <h2 className="text-xl font-bold text-black dark:text-white font-sora">
            {client ? "Edit" : "Add"} Client
          </h2>
          <button
            onClick={onClose}
            className="p-2 hover:bg-[#F3F4F6] dark:hover:bg-[#374151] rounded-lg"
          >
            <X size={20} className="text-[#6B7280] dark:text-[#9CA3AF]" />
          </button>
        </div>
        <form
          onSubmit={handleSubmit((d) => mutation.mutate(d))}
          className="p-6 space-y-4"
        >
          <div>
            <label className="block text-sm font-semibold text-[#374151] dark:text-[#D1D5DB] mb-2">
              Name *
            </label>
            <input
              {...register("name")}
              className={`w-full px-4 py-3 rounded-lg border ${errors.name ? "border-red-500" : "border-[#D1D5DB] dark:border-[#404040]"} bg-white dark:bg-[#262626] text-black dark:text-white focus:ring-2 focus:ring-[#0EA5E9]`}
            />
            {errors.name && (
              <p className="text-xs text-red-600 mt-1">{errors.name.message}</p>
            )}
          </div>
          <div>
            <label className="block text-sm font-semibold text-[#374151] dark:text-[#D1D5DB] mb-2">
              Email *
            </label>
            <input
              type="email"
              {...register("email")}
              className={`w-full px-4 py-3 rounded-lg border ${errors.email ? "border-red-500" : "border-[#D1D5DB] dark:border-[#404040]"} bg-white dark:bg-[#262626] text-black dark:text-white focus:ring-2 focus:ring-[#0EA5E9]`}
            />
            {errors.email && (
              <p className="text-xs text-red-600 mt-1">
                {errors.email.message}
              </p>
            )}
          </div>
          <div>
            <label className="block text-sm font-semibold text-[#374151] dark:text-[#D1D5DB] mb-2">
              Phone *
            </label>
            <input
              {...register("phone")}
              className={`w-full px-4 py-3 rounded-lg border ${errors.phone ? "border-red-500" : "border-[#D1D5DB] dark:border-[#404040]"} bg-white dark:bg-[#262626] text-black dark:text-white focus:ring-2 focus:ring-[#0EA5E9]`}
            />
            {errors.phone && (
              <p className="text-xs text-red-600 mt-1">
                {errors.phone.message}
              </p>
            )}
          </div>
          <div>
            <label className="block text-sm font-semibold text-[#374151] dark:text-[#D1D5DB] mb-2">
              Address *
            </label>
            <textarea
              {...register("address")}
              rows={3}
              className={`w-full px-4 py-3 rounded-lg border ${errors.address ? "border-red-500" : "border-[#D1D5DB] dark:border-[#404040]"} bg-white dark:bg-[#262626] text-black dark:text-white focus:ring-2 focus:ring-[#0EA5E9] resize-none`}
            />
            {errors.address && (
              <p className="text-xs text-red-600 mt-1">
                {errors.address.message}
              </p>
            )}
          </div>
          <div className="flex gap-3 pt-4">
            <button
              type="button"
              onClick={onClose}
              className="flex-1 px-5 py-3 rounded-lg border border-[#D1D5DB] dark:border-[#404040] text-[#374151] dark:text-[#D1D5DB] font-semibold hover:bg-[#F9FAFB] dark:hover:bg-[#2A2A2A]"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={mutation.isPending}
              className="flex-1 px-5 py-3 rounded-lg bg-gradient-to-b from-[#252525] to-[#0F0F0F] dark:from-[#FFF] dark:to-[#E0E0E0] text-white dark:text-black font-semibold disabled:opacity-50"
            >
              {mutation.isPending ? "Saving..." : client ? "Update" : "Create"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
}

function DeleteModal({ item, onConfirm, onCancel, isLoading }) {
  return (
    <div className="fixed inset-0 z-50 flex items-center justify-center p-4 bg-black/50">
      <div className="bg-white dark:bg-[#1E1E1E] rounded-2xl w-full max-w-md border border-[#E6E6E6] dark:border-[#333333]">
        <div className="flex justify-center pt-6">
          <div className="w-16 h-16 rounded-full bg-red-50 dark:bg-red-900/20 flex items-center justify-center">
            <AlertTriangle
              size={32}
              className="text-red-600 dark:text-red-400"
            />
          </div>
        </div>
        <div className="p-6 text-center">
          <h2 className="text-xl font-bold text-black dark:text-white mb-2 font-sora">
            Delete Client
          </h2>
          <p className="text-sm text-[#6B7280] dark:text-[#9CA3AF]">
            Delete "{item.name}"? This cannot be undone.
          </p>
        </div>
        <div className="flex gap-3 p-6 pt-0">
          <button
            onClick={onCancel}
            disabled={isLoading}
            className="flex-1 px-5 py-3 rounded-lg border border-[#D1D5DB] dark:border-[#404040] text-[#374151] dark:text-[#D1D5DB] font-semibold"
          >
            Cancel
          </button>
          <button
            onClick={onConfirm}
            disabled={isLoading}
            className="flex-1 px-5 py-3 rounded-lg bg-red-600 text-white font-semibold"
          >
            {isLoading ? "Deleting..." : "Delete"}
          </button>
        </div>
      </div>
    </div>
  );
}

export default function ClientsPage() {
  const [modal, setModal] = useState(null);
  const [deleteModal, setDeleteModal] = useState(null);
  const [expanded, setExpanded] = useState(null);
  const queryClient = useQueryClient();

  const { data: clientsData, isLoading } = useQuery({
    queryKey: ["clients"],
    queryFn: async () => {
      const res = await fetch("/api/clients");
      if (!res.ok) throw new Error("Failed to fetch");
      return res.json();
    },
  });

  const { data: usersData } = useQuery({
    queryKey: ["users", expanded],
    queryFn: async () => {
      const res = await fetch(`/api/users?clientId=${expanded}`);
      if (!res.ok) throw new Error("Failed");
      return res.json();
    },
    enabled: !!expanded,
  });

  const deleteMutation = useMutation({
    mutationFn: async (id) => {
      const res = await fetch(`/api/clients?id=${id}`, { method: "DELETE" });
      if (!res.ok) throw new Error("Failed");
      return res.json();
    },
    onSuccess: () => {
      queryClient.invalidateQueries(["clients"]);
      setDeleteModal(null);
    },
  });

  const clients = clientsData?.data || [];
  const users = usersData?.data || [];

  return (
    <div className="min-h-screen bg-[#F3F3F3] dark:bg-[#0A0A0A] p-4 md:p-8">
      <div className="max-w-7xl mx-auto">
        <div className="mb-6">
          <a
            href="/"
            className="inline-flex items-center gap-2 text-sm text-[#6B7280] dark:text-[#9CA3AF] hover:text-black dark:hover:text-white mb-4"
          >
            <ArrowLeft size={16} /> Back to Home
          </a>
          <div className="flex items-center justify-between">
            <div>
              <h1 className="text-3xl font-bold text-black dark:text-white font-sora">
                Clients & Users
              </h1>
              <p className="text-sm text-[#6F6F6F] dark:text-[#AAAAAA] mt-1">
                Manage clients and users
              </p>
            </div>
            <button
              onClick={() => setModal({})}
              className="flex items-center gap-2 h-11 px-5 bg-gradient-to-b from-[#252525] to-[#0F0F0F] dark:from-[#FFF] dark:to-[#E0E0E0] text-white dark:text-black font-semibold rounded-full hover:scale-105 active:scale-95"
            >
              <Plus size={18} />
              Add Client
            </button>
          </div>
        </div>

        <div className="bg-white dark:bg-[#1E1E1E] rounded-xl border border-[#E6E6E6] dark:border-[#333333] overflow-hidden">
          {isLoading ? (
            <div className="p-12 text-center">Loading...</div>
          ) : clients.length === 0 ? (
            <div className="p-12 text-center text-[#6B7280]">
              No clients yet
            </div>
          ) : (
            <table className="w-full">
              <thead className="border-b border-[#E6E6E6] dark:border-[#333333] bg-[#F9FAFB] dark:bg-[#262626]">
                <tr>
                  <th className="text-left py-4 px-6 text-xs font-semibold text-[#6B7280] dark:text-[#9CA3AF] uppercase w-12"></th>
                  <th className="text-left py-4 px-6 text-xs font-semibold text-[#6B7280] dark:text-[#9CA3AF] uppercase">
                    Name
                  </th>
                  <th className="text-left py-4 px-6 text-xs font-semibold text-[#6B7280] dark:text-[#9CA3AF] uppercase">
                    Email
                  </th>
                  <th className="text-left py-4 px-6 text-xs font-semibold text-[#6B7280] dark:text-[#9CA3AF] uppercase">
                    Phone
                  </th>
                  <th className="text-left py-4 px-6 text-xs font-semibold text-[#6B7280] dark:text-[#9CA3AF] uppercase">
                    Address
                  </th>
                  <th className="text-right py-4 px-6 text-xs font-semibold text-[#6B7280] dark:text-[#9CA3AF] uppercase">
                    Actions
                  </th>
                </tr>
              </thead>
              <tbody>
                {clients.map((c) => (
                  <>
                    <tr
                      key={c.id}
                      className="border-b border-[#E6E6E6] dark:border-[#333333] hover:bg-[#F9FAFB] dark:hover:bg-[#262626]"
                    >
                      <td className="py-4 px-6">
                        <button
                          onClick={() =>
                            setExpanded(expanded === c.id ? null : c.id)
                          }
                          className="p-1 hover:bg-[#E5E7EB] dark:hover:bg-[#374151] rounded"
                        >
                          {expanded === c.id ? (
                            <ChevronDown size={18} />
                          ) : (
                            <ChevronRight size={18} />
                          )}
                        </button>
                      </td>
                      <td className="py-4 px-6 font-medium text-black dark:text-white">
                        {c.name}
                      </td>
                      <td className="py-4 px-6 text-[#6B7280] dark:text-[#9CA3AF]">
                        {c.email}
                      </td>
                      <td className="py-4 px-6 text-[#6B7280] dark:text-[#9CA3AF]">
                        {c.phone}
                      </td>
                      <td className="py-4 px-6 text-[#6B7280] dark:text-[#9CA3AF]">
                        {c.address}
                      </td>
                      <td className="py-4 px-6 text-right">
                        <div className="flex items-center justify-end gap-2">
                          <button
                            onClick={() => setModal(c)}
                            className="p-2 hover:bg-[#E5E7EB] dark:hover:bg-[#374151] rounded-lg"
                          >
                            <Edit2 size={16} className="text-[#6B7280]" />
                          </button>
                          <button
                            onClick={() => setDeleteModal(c)}
                            className="p-2 hover:bg-red-50 dark:hover:bg-red-900/20 rounded-lg"
                          >
                            <Trash2 size={16} className="text-red-600" />
                          </button>
                        </div>
                      </td>
                    </tr>
                    {expanded === c.id && (
                      <tr>
                        <td
                          colSpan="6"
                          className="bg-[#F9FAFB] dark:bg-[#1A1A1A] p-6"
                        >
                          <div className="ml-12">
                            <h3 className="text-sm font-semibold text-[#374151] dark:text-[#D1D5DB] mb-3">
                              Users for {c.name}
                            </h3>
                            {users.length === 0 ? (
                              <p className="text-sm text-[#6B7280]">No users</p>
                            ) : (
                              <table className="w-full bg-white dark:bg-[#262626] rounded-lg">
                                <thead className="border-b border-[#E6E6E6] dark:border-[#333333]">
                                  <tr>
                                    <th className="text-left py-3 px-4 text-xs font-semibold text-[#6B7280] uppercase">
                                      Name
                                    </th>
                                    <th className="text-left py-3 px-4 text-xs font-semibold text-[#6B7280] uppercase">
                                      Email
                                    </th>
                                    <th className="text-left py-3 px-4 text-xs font-semibold text-[#6B7280] uppercase">
                                      Role
                                    </th>
                                    <th className="text-left py-3 px-4 text-xs font-semibold text-[#6B7280] uppercase">
                                      Department
                                    </th>
                                  </tr>
                                </thead>
                                <tbody>
                                  {users.map((u) => (
                                    <tr
                                      key={u.id}
                                      className="border-b border-[#E6E6E6] dark:border-[#333333] last:border-0"
                                    >
                                      <td className="py-3 px-4 text-sm text-black dark:text-white">
                                        {u.firstName} {u.lastName}
                                      </td>
                                      <td className="py-3 px-4 text-sm text-[#6B7280] dark:text-[#9CA3AF]">
                                        {u.email}
                                      </td>
                                      <td className="py-3 px-4 text-sm">
                                        <span className="px-2 py-1 bg-[#DBEAFE] dark:bg-[#1E3A8A] text-[#1E40AF] dark:text-[#93C5FD] rounded-full text-xs">
                                          {u.role}
                                        </span>
                                      </td>
                                      <td className="py-3 px-4 text-sm text-[#6B7280] dark:text-[#9CA3AF]">
                                        {u.department}
                                      </td>
                                    </tr>
                                  ))}
                                </tbody>
                              </table>
                            )}
                          </div>
                        </td>
                      </tr>
                    )}
                  </>
                ))}
              </tbody>
            </table>
          )}
        </div>
      </div>

      {modal && (
        <ClientModal
          client={modal.id ? modal : null}
          onClose={() => setModal(null)}
        />
      )}
      {deleteModal && (
        <DeleteModal
          item={deleteModal}
          onConfirm={() => deleteMutation.mutate(deleteModal.id)}
          onCancel={() => setDeleteModal(null)}
          isLoading={deleteMutation.isPending}
        />
      )}
    </div>
  );
}

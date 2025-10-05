import React, { useEffect, useState } from "react";
import { getTemplates, getTemplateClauses } from "../api/api";
import ClauseList from "./ClauseList";

const TemplateEditor = () => {
  const [templates, setTemplates] = useState([]);
  const [selectedTemplate, setSelectedTemplate] = useState(null);
  const [clauses, setClauses] = useState([]);

  useEffect(() => {
    const fetchTemplates = async () => {
      const data = await getTemplates();
      setTemplates(data);
    };
    fetchTemplates();
  }, []);

  const handleTemplateSelect = async (e) => {
    const id = e.target.value;
    setSelectedTemplate(id);
    const templateData = await getTemplateClauses(id);
    setClauses(templateData.clauses);
  };

  return (
    <div className="p-6 max-w-4xl mx-auto">
      <h1 className="text-2xl font-bold mb-4">Template Editor</h1>

      <select
        className="border border-gray-300 rounded-md p-2 mb-6 w-full"
        value={selectedTemplate || ""}
        onChange={handleTemplateSelect}
      >
        <option value="" disabled>Select a template</option>
        {templates.map((t) => (
          <option key={t.id} value={t.id}>{t.name}</option>
        ))}
      </select>

      {clauses.length > 0 && (
        <div>
          <h2 className="text-xl font-semibold mb-2">Clauses</h2>
          <ClauseList clauses={clauses} setClauses={setClauses} />
        </div>
      )}
    </div>
  );
};

export default TemplateEditor;

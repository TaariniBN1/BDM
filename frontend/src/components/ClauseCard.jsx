import React from "react";
import { FiMove, FiTrash2 } from "react-icons/fi";

const ClauseCard = ({ clause }) => {
  return (
    <div className="bg-white shadow-md p-4 rounded-md mb-2 flex justify-between items-center hover:bg-blue-50 transition">
      <div className="flex items-center gap-2">
        <FiMove className="text-gray-400 cursor-move" />
        <div>
          <h4 className="font-semibold">{clause.name}</h4>
          <p className="text-gray-600 text-sm">{clause.content}</p>
        </div>
      </div>
      <FiTrash2 className="text-red-400 hover:text-red-600 cursor-pointer" />
    </div>
  );
};

export default ClauseCard;

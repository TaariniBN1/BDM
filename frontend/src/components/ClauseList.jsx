import React from "react";
import { DragDropContext, Droppable, Draggable } from "@hello-pangea/dnd";
import ClauseCard from "./ClauseCard";

const ClauseList = ({ clauses, setClauses }) => {

  const handleOnDragEnd = (result) => {
    if (!result.destination) return;

    const items = Array.from(clauses);
    const [reorderedItem] = items.splice(result.source.index, 1);
    items.splice(result.destination.index, 0, reorderedItem);

    setClauses(items);
  };

  return (
    <DragDropContext onDragEnd={handleOnDragEnd}>
      <Droppable droppableId="clauses">
        {(provided) => (
          <div {...provided.droppableProps} ref={provided.innerRef}>
            {clauses.map((clause, index) => (
              <Draggable key={clause.id} draggableId={clause.id.toString()} index={index}>
                {(provided) => (
                  <div
                    ref={provided.innerRef}
                    {...provided.draggableProps}
                    {...provided.dragHandleProps}
                  >
                    <ClauseCard clause={clause} />
                  </div>
                )}
              </Draggable>
            ))}
            {provided.placeholder}
          </div>
        )}
      </Droppable>
    </DragDropContext>
  );
};

export default ClauseList;

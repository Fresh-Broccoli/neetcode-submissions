class MinStack:

    def __init__(self):
        self.stack = []
        # Maintain an auxiliary min stack for keeping track
        # of mins
        self.order_stack = []

    def push(self, val: int) -> None:
        self.stack.append(val)
        if len(self.order_stack) > 0:
            if self.order_stack[-1] >= val:
                self.order_stack.append(val)
        else:
            self.order_stack.append(val)

    def pop(self) -> None:
        popped_val = self.stack.pop()
        if popped_val == self.order_stack[-1]:
            self.order_stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.order_stack[-1]

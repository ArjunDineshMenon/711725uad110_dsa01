class MyQueue:

  def __init__(self):
    self.inbox = []  # new items are pushed here
    self.outbox = []  # items leave from the top of this one

  def _transfer(self):
    if not self.outbox:
      while self.inbox:
        self.outbox.append(self.inbox.pop())

  def push(self, x):
    self.inbox.append(x)

  def pop(self):
    self._transfer()
    return self.outbox.pop() if self.outbox else None

  def peek(self):
    self._transfer()
    return self.outbox[-1] if self.outbox else None

  def empty(self):
    return not self.inbox and not self.outbox


q = MyQueue()
q.push(1)
q.push(2)
print(q.peek())  # 1
print(q.pop())  # 1
print(q.empty())  # False
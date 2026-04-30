class Node ():
    def __init__(self, data) :
        self.data = data
        self.next = None
class Queue () :
    def __init__(self):
        self.front = None
        self.rear = None   
    def enqueue(self, data):
        temp = Node(data)
        if self.rear == None:
            self.front =self.rear = temp
        else:
            self.rear.next = temp
            self.rear = temp 
    def dequeue(self):
        if self.front == None:
            return None
        else:
            temp = self.front
            self.front = temp.next
            if self.front == None:
                self.rear = None
            return temp.data
    def is_empty(self):
        return self.front == None
    def print_queue(self):
        if self.front == None:
            print ("No open tickets.")
        else:
            print("Open Tickets:")
            current = self.front
            while current != None:
                print(current.data)
                current = current.next
class Stack () :
    def __init__(self):
        self.top = None
    def push(self, data):
        temp = Node(data)
        temp.next = self.top
        self.top = temp
    def pop(self):
        if self.top == None:
            return None
        else:
            temp = self.top
            self.top = temp.next
            return temp.data
    def peek(self):
        if self.top == None:
            return None
        else:
            return self.top.data
    def is_empty(self):
        return self.top == None
    
class Ticket :
    def __init__(self, ticket_number, issue):
        self.ticket_number = ticket_number
        self.issue = issue
    def __str__(self):
        return self.ticket_number + "_" + self.issue
    
class TicketingSystem:
    def __init__(self):
        self.tickets = Queue ()
        self.closed_tickets = Stack ()
    def add_ticket(self, ticket):
        self.tickets.enqueue(ticket)
    def list_ticket(self, ticket):
        self.tickets.print_queue()
    def close_ticket(self):
        closed_ticket = self.tickets.dequeue
        if closed_ticket == None:
            print("No tickets to close.")
        else:
            self.closed_tickets.push(closed_ticket)
            print("Closed Ticket:" , closed_ticket)
    def review_all_closed_tickets(self):
        if self.closed_tickets.is_empty():
            print("No closed tickets to review.")
        else:
            temp_stack = Stack ()
        while not self.closed_tickets.is_empty():
            ticket = self.closed_tickets.pop()
            temp_stack.push(ticket)
        print ("All Closed Tickets:")
        while not temp_stack.is_empty():
            ticket = temp_stack.pop()
            print(ticket)
            self.closed_tickets.push(ticket)
    def main():
        system = TicketingSystem()
        ticket_counter = 1
        while True:
            print()
            print("Thibodeaux's Tech Triage - Ticketing System")
            print("1. Open a new ticket")
            print("2. List open tickets")
            print("3. Close a ticket")
            print("4. Review all closed tickets")
            print("5. Review previously closed ticket")
            print("6. Quit")
            choice = input ("Choose an action (1-6): ")
            if choice == "1":
                issue = input("Enter the issue description:")
                ticket_number = "#" + str(ticket_counter)
                new_ticket = Ticket(ticket_number, issue)
                system.add_ticket(new_ticket)
                ticket_counter += 1
                print ("Ticket", ticket_number, "opened.")
            elif choice == "2":
                system.list_tickets()
            elif choice == "3":
                system.close_ticket()
            elif choice == "4":
                system.review_all_closed_tickets()
            elif choice == "5":
                system.review_previously_closed_ticket()
            elif choice == "6":
                print("Exiting the ticketing system. Goodbye.")
                break
            else:
                print("Invalid choice. Please select a valid option.")
    main()                                    
                       
                
                
            
                
            
                
        

            
             

    
        

                                                       
            
                                 
        
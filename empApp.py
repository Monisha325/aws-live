import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from PIL import Image, ImageTk
import sqlite3
import os

class EmployeeDatabase:
    def __init__(self, root):
        self.root = root
        self.root.title("Employee Database Management")
        self.root.geometry("800x600")
        self.root.configure(bg='#f5f7fa')
        
        # Initialize database
        self.init_database()
        
        # Create GUI
        self.create_gui()
    
    def init_database(self):
        """Initialize SQLite database"""
        self.conn = sqlite3.connect('employee_database.db')
        self.cursor = self.conn.cursor()
        
        # Create employees table if it doesn't exist
        self.cursor.execute('''
            CREATE TABLE IF NOT EXISTS employees (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                employee_id TEXT UNIQUE,
                first_name TEXT,
                last_name TEXT,
                primary_skills TEXT,
                photo_path TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        self.conn.commit()
    
    def create_gui(self):
        # Header
        header_frame = tk.Frame(self.root, bg='#3498db', height=100)
        header_frame.pack(fill='x', padx=20, pady=(20, 10))
        header_frame.pack_propagate(False)
        
        title_label = tk.Label(
            header_frame,
            text="Employee Database Management",
            font=('Segoe UI', 20, 'bold'),
            fg='white',
            bg='#3498db'
        )
        title_label.pack(expand=True)
        
        subtitle_label = tk.Label(
            header_frame,
            text="Add and manage employee information efficiently",
            font=('Segoe UI', 12),
            fg='white',
            bg='#3498db'
        )
        subtitle_label.pack(expand=True)
        
        # Main content frame
        content_frame = tk.Frame(self.root, bg='white', relief='raised', bd=1)
        content_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        # Section title
        section_title = tk.Frame(content_frame, bg='#f8f9fa', height=50)
        section_title.pack(fill='x', padx=0, pady=0)
        section_title.pack_propagate(False)
        
        title_label = tk.Label(
            section_title,
            text="ADD EMPLOYEE INFORMATION",
            font=('Segoe UI', 14, 'bold'),
            fg='#2c3e50',
            bg='#f8f9fa'
        )
        title_label.pack(side='left', padx=20, pady=15)
        
        # Form frame
        form_frame = tk.Frame(content_frame, bg='white')
        form_frame.pack(fill='both', expand=True, padx=25, pady=25)
        
        # Employee ID
        tk.Label(
            form_frame,
            text="Employee ID:",
            font=('Segoe UI', 11, 'bold'),
            bg='white',
            fg='#444'
        ).grid(row=0, column=0, sticky='w', pady=(0, 5))
        
        self.employee_id = tk.Entry(
            form_frame,
            font=('Segoe UI', 11),
            width=40,
            relief='solid',
            bd=1
        )
        self.employee_id.grid(row=1, column=0, sticky='w', pady=(0, 15))
        
        # First Name
        tk.Label(
            form_frame,
            text="First Name:",
            font=('Segoe UI', 11, 'bold'),
            bg='white',
            fg='#444'
        ).grid(row=2, column=0, sticky='w', pady=(0, 5))
        
        self.first_name = tk.Entry(
            form_frame,
            font=('Segoe UI', 11),
            width=40,
            relief='solid',
            bd=1
        )
        self.first_name.grid(row=3, column=0, sticky='w', pady=(0, 15))
        
        # Last Name
        tk.Label(
            form_frame,
            text="Last Name:",
            font=('Segoe UI', 11, 'bold'),
            bg='white',
            fg='#444'
        ).grid(row=4, column=0, sticky='w', pady=(0, 5))
        
        self.last_name = tk.Entry(
            form_frame,
            font=('Segoe UI', 11),
            width=40,
            relief='solid',
            bd=1
        )
        self.last_name.grid(row=5, column=0, sticky='w', pady=(0, 15))
        
        # Primary Skills
        tk.Label(
            form_frame,
            text="Primary Skills:",
            font=('Segoe UI', 11, 'bold'),
            bg='white',
            fg='#444'
        ).grid(row=6, column=0, sticky='w', pady=(0, 5))
        
        self.primary_skills = tk.Entry(
            form_frame,
            font=('Segoe UI', 11),
            width=40,
            relief='solid',
            bd=1
        )
        self.primary_skills.grid(row=7, column=0, sticky='w', pady=(0, 15))
        
        # Photo Upload
        tk.Label(
            form_frame,
            text="Employee Photo:",
            font=('Segoe UI', 11, 'bold'),
            bg='white',
            fg='#444'
        ).grid(row=8, column=0, sticky='w', pady=(0, 5))
        
        photo_frame = tk.Frame(form_frame, bg='white')
        photo_frame.grid(row=9, column=0, sticky='w', pady=(0, 20))
        
        self.photo_path = tk.StringVar()
        self.photo_path.set("No file chosen")
        
        self.photo_label = tk.Label(
            photo_frame,
            textvariable=self.photo_path,
            font=('Segoe UI', 10),
            bg='#f9f9f9',
            relief='solid',
            bd=1,
            width=30,
            anchor='w',
            padx=10
        )
        self.photo_label.pack(side='left', padx=(0, 10))
        
        self.browse_btn = tk.Button(
            photo_frame,
            text="Browse",
            font=('Segoe UI', 10),
            bg='#3498db',
            fg='white',
            relief='flat',
            command=self.browse_photo
        )
        self.browse_btn.pack(side='left')
        
        # Buttons frame
        button_frame = tk.Frame(form_frame, bg='white')
        button_frame.grid(row=10, column=0, sticky='w', pady=(10, 0))
        
        # Add Employee button
        self.add_btn = tk.Button(
            button_frame,
            text="ADD EMPLOYEE TO DATABASE",
            font=('Segoe UI', 11, 'bold'),
            bg='#3498db',
            fg='white',
            relief='flat',
            padx=20,
            pady=10,
            command=self.add_employee
        )
        self.add_btn.pack(side='left', padx=(0, 15))
        
        # Get Employee Info button
        self.get_info_btn = tk.Button(
            button_frame,
            text="GET EMPLOYEE INFORMATION",
            font=('Segoe UI', 11, 'bold'),
            bg='#95a5a6',
            fg='white',
            relief='flat',
            padx=20,
            pady=10,
            command=self.get_employee_info
        )
        self.get_info_btn.pack(side='left')
        
        # Success message label (initially hidden)
        self.success_label = tk.Label(
            form_frame,
            text="✓ Employee information added successfully to the database!",
            font=('Segoe UI', 10, 'bold'),
            bg='#d4edda',
            fg='#155724',
            padx=15,
            pady=10
        )
        self.success_label.grid(row=11, column=0, sticky='w', pady=(15, 0))
        self.success_label.grid_remove()
        
        # Footer
        footer_frame = tk.Frame(self.root, bg='#f8f9fa', height=40)
        footer_frame.pack(fill='x', padx=20, pady=(10, 20))
        footer_frame.pack_propagate(False)
        
        footer_label = tk.Label(
            footer_frame,
            text="Employee Database System © 2023 | Secure • Efficient • Reliable",
            font=('Segoe UI', 10),
            fg='#7f8c8d',
            bg='#f8f9fa'
        )
        footer_label.pack(expand=True)
    
    def browse_photo(self):
        """Open file dialog to select employee photo"""
        file_path = filedialog.askopenfilename(
            title="Select Employee Photo",
            filetypes=[("Image files", "*.jpg *.jpeg *.png *.gif")]
        )
        if file_path:
            self.photo_path.set(os.path.basename(file_path))
            self.selected_photo = file_path
    
    def add_employee(self):
        """Add employee to database"""
        # Get form data
        employee_id = self.employee_id.get().strip()
        first_name = self.first_name.get().strip()
        last_name = self.last_name.get().strip()
        primary_skills = self.primary_skills.get().strip()
        photo_path = self.selected_photo if hasattr(self, 'selected_photo') else None
        
        # Validate required fields
        if not employee_id or not first_name or not last_name:
            messagebox.showerror("Error", "Please fill in all required fields (Employee ID, First Name, Last Name)")
            return
        
        try:
            # Insert into database
            self.cursor.execute('''
                INSERT INTO employees (employee_id, first_name, last_name, primary_skills, photo_path)
                VALUES (?, ?, ?, ?, ?)
            ''', (employee_id, first_name, last_name, primary_skills, photo_path))
            
            self.conn.commit()
            
            # Show success message
            self.show_success_message()
            
            # Clear form
            self.clear_form()
            
        except sqlite3.IntegrityError:
            messagebox.showerror("Error", "Employee ID already exists in the database")
        except Exception as e:
            messagebox.showerror("Error", f"An error occurred: {str(e)}")
    
    def show_success_message(self):
        """Show and hide success message"""
        self.success_label.grid()
        self.root.after(5000, self.success_label.grid_remove)
    
    def clear_form(self):
        """Clear all form fields"""
        self.employee_id.delete(0, tk.END)
        self.first_name.delete(0, tk.END)
        self.last_name.delete(0, tk.END)
        self.primary_skills.delete(0, tk.END)
        self.photo_path.set("No file chosen")
        if hasattr(self, 'selected_photo'):
            del self.selected_photo
    
    def get_employee_info(self):
        """Open employee search interface"""
        search_window = tk.Toplevel(self.root)
        search_window.title("Get Employee Information")
        search_window.geometry("600x400")
        search_window.configure(bg='white')
        
        # Search frame
        search_frame = tk.Frame(search_window, bg='white', relief='raised', bd=1)
        search_frame.pack(fill='x', padx=20, pady=20)
        
        tk.Label(
            search_frame,
            text="SEARCH EMPLOYEE",
            font=('Segoe UI', 14, 'bold'),
            bg='white',
            fg='#2c3e50'
        ).pack(pady=10)
        
        # Search input
        search_input_frame = tk.Frame(search_frame, bg='white')
        search_input_frame.pack(fill='x', padx=20, pady=10)
        
        tk.Label(
            search_input_frame,
            text="Employee ID:",
            font=('Segoe UI', 11, 'bold'),
            bg='white'
        ).pack(side='left')
        
        search_entry = tk.Entry(
            search_input_frame,
            font=('Segoe UI', 11),
            width=20,
            relief='solid',
            bd=1
        )
        search_entry.pack(side='left', padx=10)
        
        search_btn = tk.Button(
            search_input_frame,
            text="Search",
            font=('Segoe UI', 10, 'bold'),
            bg='#3498db',
            fg='white',
            relief='flat',
            command=lambda: self.search_employee(search_entry.get(), results_text)
        )
        search_btn.pack(side='left', padx=10)
        
        # Results area
        results_frame = tk.Frame(search_window, bg='white', relief='solid', bd=1)
        results_frame.pack(fill='both', expand=True, padx=20, pady=(0, 20))
        
        results_text = tk.Text(
            results_frame,
            font=('Segoe UI', 10),
            wrap='word',
            padx=10,
            pady=10
        )
        results_text.pack(fill='both', expand=True, padx=5, pady=5)
        
        # Add scrollbar
        scrollbar = tk.Scrollbar(results_text)
        scrollbar.pack(side='right', fill='y')
        results_text.config(yscrollcommand=scrollbar.set)
        scrollbar.config(command=results_text.yview)
    
    def search_employee(self, employee_id, results_text):
        """Search for employee in database"""
        results_text.delete(1.0, tk.END)
        
        if not employee_id:
            results_text.insert(tk.END, "Please enter an Employee ID to search.")
            return
        
        try:
            self.cursor.execute('''
                SELECT * FROM employees WHERE employee_id = ?
            ''', (employee_id,))
            
            employee = self.cursor.fetchone()
            
            if employee:
                results_text.insert(tk.END, f"Employee Found:\n\n")
                results_text.insert(tk.END, f"Employee ID: {employee[1]}\n")
                results_text.insert(tk.END, f"First Name: {employee[2]}\n")
                results_text.insert(tk.END, f"Last Name: {employee[3]}\n")
                results_text.insert(tk.END, f"Primary Skills: {employee[4]}\n")
                results_text.insert(tk.END, f"Photo: {employee[5] if employee[5] else 'No photo'}\n")
            else:
                results_text.insert(tk.END, f"No employee found with ID: {employee_id}")
                
        except Exception as e:
            results_text.insert(tk.END, f"Error searching for employee: {str(e)}")
    
    def __del__(self):
        """Close database connection when object is destroyed"""
        if hasattr(self, 'conn'):
            self.conn.close()

def main():
    root = tk.Tk()
    app = EmployeeDatabase(root)
    root.mainloop()

if __name__ == "__main__":
    main()
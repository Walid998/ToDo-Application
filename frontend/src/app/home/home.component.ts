import { Component, inject, OnInit } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { TodoService } from '../todo.service';
import { Todo } from '../models/todo.model';

@Component({
  selector: 'app-home',
  imports: [FormsModule],
  templateUrl: './home.component.html',
  styleUrl: './home.component.scss',
})
export class HomeComponent implements OnInit {
  todoService = inject(TodoService);
  todos: Todo[] = [];
  newTodoTitle: string = '';
  newTodoDescription: string = '';
  newTodoPriority: 'low' | 'medium' | 'high' = 'low';
  
  isLoading = false; // Track the loading state
  errorMessage = ''; // Track if something goes wrong

  ngOnInit(): void {
      this.loadTodos();
  }

  loadTodos() {
    this.isLoading = true; // Start loading
    this.errorMessage = ''; // Reset error message
    this.todoService.getTodos().subscribe({
      next: (todos) => {
        this.todos = todos;
        this.isLoading = false; // Stop loading
      },
      error: (error) => {
        this.errorMessage = error.message; // Set error message
        this.isLoading = false; // Stop loading
      }
    });
  }

  addTodo() {
    this.todoService.addTodo({
      title: this.newTodoTitle,
      description: this.newTodoDescription || undefined,
      completed: false,
      priority: this.newTodoPriority,
    }).subscribe({
      next: () => {
        this.newTodoTitle = '';
        this.newTodoDescription = '';
        this.newTodoPriority = 'low';
        this.loadTodos();
      },
      error: (error) => {
        this.errorMessage = error.message; // Set error message
      }
    });
  }

  toggleTodo(todo: Todo) {
    this.todoService.updateTodo({ ...todo, completed: !todo.completed }).subscribe({
      next: () => {
        this.loadTodos();
      },
      error: (error) => {
        this.errorMessage = error.message; // Set error message
      }
    });
    //todo.completed = !todo.completed;
    //this.todoService.updateTodo(todo).subscribe();
  }

  updateTodo(todo: Todo) {
    this.todoService.updateTodo(todo).subscribe({
      next: () => {
        this.loadTodos();
      },
      error: (error) => {
        this.errorMessage = error.message; // Set error message
      }
    });
  }

  deleteTodo(id: number) {
    this.todoService.deleteTodo(id).subscribe({
      next: () => {
        this.loadTodos();
      },
      error: (error) => {
        this.errorMessage = error.message; // Set error message
      }
    });
  }
}

// what about callback hell in the behavior of subscribe?
// we can use async/await to avoid callback hell
// but we can also use the pipe method to chain the observables
// we can also use the switchMap method to chain the observables
// we can also use the mergeMap method to chain the observables
// we can also use the concatMap method to chain the observables
// we can also use the exhaustMap method to chain the observables
// we can also use the concatMap method to chain the observables
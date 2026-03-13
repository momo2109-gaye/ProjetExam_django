import { Component, OnInit } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';

@Component({
  selector: 'app-task-list',
  template: `
    <ul>
      <li *ngFor="let task of tasks">{{ task.title }} - Statut: {{ task.status }}</li>
    </ul>
    <h3>Stats</h3>
    <p>Prime: {{ stats.prime }} FCFA</p>
  `
})
export class TaskListComponent implements OnInit {
  tasks: any[] = [];
  stats: any = {};

  constructor(private http: HttpClient) {}

  ngOnInit() {
    const headers = new HttpHeaders({ Authorization: `Bearer ${localStorage.getItem('token')}` });
    this.http.get('http://localhost:8000/api/tasks/', { headers }).subscribe(data => this.tasks = data as any[]);
    this.http.get('http://localhost:8000/api/stats/', { headers }).subscribe(data => this.stats = data);
  }
}
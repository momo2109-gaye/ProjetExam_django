import { Component, OnInit } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';

@Component({
  selector: 'app-project-list',
  template: `
    <ul>
      <li *ngFor="let project of projects">{{ project.name }}</li>
    </ul>
  `
})
export class ProjectListComponent implements OnInit {
  projects: any[] = [];

  constructor(private http: HttpClient) {}

  ngOnInit() {
    const headers = new HttpHeaders({ Authorization: `Bearer ${localStorage.getItem('token')}` });
    this.http.get('http://localhost:8000/api/projects/', { headers }).subscribe(data => this.projects = data as any[]);
  }
}
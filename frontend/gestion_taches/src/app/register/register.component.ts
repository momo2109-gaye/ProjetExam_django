import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';

@Component({
  selector: 'app-register',
  template: `
    <form (submit)="register()">
      <input [(ngModel)]="username" placeholder="Username">
      <input [(ngModel)]="email" placeholder="Email">
      <input [(ngModel)]="password" type="password" placeholder="Password">
      <select [(ngModel)]="user_type">
        <option value="student">Étudiant</option>
        <option value="professor">Professeur</option>
      </select>
      <button type="submit">Register</button>
    </form>
  `
})
export class RegisterComponent {
  username = ''; email = ''; password = ''; user_type = 'student';

  constructor(private http: HttpClient, private router: Router) {}

  register() {
    this.http.post('http://localhost:8000/api/register/', { username: this.username, email: this.email, password: this.password, user_type: this.user_type }).subscribe(() => this.router.navigate(['/login']));
  }
}
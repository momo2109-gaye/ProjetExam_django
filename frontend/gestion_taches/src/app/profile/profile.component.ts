import { Component, OnInit } from '@angular/core';
import { HttpClient, HttpHeaders } from '@angular/common/http';

@Component({
  selector: 'app-profile',
  template: `
    <h2>Profil</h2>
    <p>Type: {{ profile.user_type }}</p>
    <!-- Formulaire pour update -->
  `
})
export class ProfileComponent implements OnInit {
  profile: any = {};

  constructor(private http: HttpClient) {}

  ngOnInit() {
    const headers = new HttpHeaders({ Authorization: `Bearer ${localStorage.getItem('token')}` });
    this.http.get('http://localhost:8000/api/profiles/', { headers }).subscribe(data => this.profile = data[0]);
  }
}
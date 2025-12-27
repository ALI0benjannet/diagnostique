import { Component, signal, computed, inject, ElementRef, ViewChild } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { HttpClient, HttpClientModule } from '@angular/common/http';
import { TranslationService, Language } from './translation.service';

interface Detection {
  class: string;
  confidence: number;
  bbox: number[];
}

interface PredictionResult {
  success: boolean;
  image: string;
  detections: Detection[];
  total_detections: number;
  error?: string;
}

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, HttpClientModule, FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.scss'
})
export class App {
  private http = inject(HttpClient);
  private translationService = inject(TranslationService);
  private apiUrl = 'http://localhost:5000';

  // Expose Object for template
  protected Object = Object;

  @ViewChild('fileInput') fileInput!: ElementRef<HTMLInputElement>;

  // Signals for reactive state
  protected readonly serverStatus = signal<'online' | 'offline' | 'checking'>('checking');
  protected readonly selectedFile = signal<File | null>(null);
  protected readonly previewUrl = signal<string | null>(null);
  protected readonly resultImage = signal<string | null>(null);
  protected readonly detections = signal<Detection[]>([]);
  protected readonly isLoading = signal(false);
  protected readonly isDragOver = signal(false);
  protected readonly error = signal<string | null>(null);
  protected readonly analysisTime = signal<number | null>(null);
  protected readonly currentLanguage = this.translationService.getCurrentLanguage();

  // Computed values
  protected readonly totalDetections = computed(() => this.detections().length);
  protected readonly averageConfidence = computed(() => {
    const dets = this.detections();
    if (dets.length === 0) return 0;
    return dets.reduce((sum, d) => sum + d.confidence, 0) / dets.length * 100;
  });
  protected readonly hasResults = computed(() => this.resultImage() !== null);
  protected readonly groupedDetections = computed(() => {
    const groups: { [key: string]: { count: number; avgConfidence: number } } = {};
    this.detections().forEach(d => {
      const translatedClass = this.translationService.translate(d.class);
      if (!groups[translatedClass]) {
        groups[translatedClass] = { count: 0, avgConfidence: 0 };
      }
      groups[translatedClass].count++;
      groups[translatedClass].avgConfidence += d.confidence;
    });
    Object.keys(groups).forEach(key => {
      groups[key].avgConfidence = (groups[key].avgConfidence / groups[key].count) * 100;
    });
    return groups;
  });

  // Selected language bound to the template via ngModel
  protected selectedLanguage: Language = this.currentLanguage();

  changeLanguage(lang: Language | string): void {
    const l = (lang as Language);
    this.selectedLanguage = l;
    this.translationService.setLanguage(l);
  }

  translate(key: string): string {
    return this.translationService.translate(key);
  }

  constructor() {
    this.checkServerStatus();
    setInterval(() => this.checkServerStatus(), 5000);
  }

  private checkServerStatus(): void {
    this.http.get(`${this.apiUrl}/health`).subscribe({
      next: () => this.serverStatus.set('online'),
      error: () => this.serverStatus.set('offline')
    });
  }

  onDragOver(event: DragEvent): void {
    event.preventDefault();
    event.stopPropagation();
    this.isDragOver.set(true);
  }

  onDragLeave(event: DragEvent): void {
    event.preventDefault();
    event.stopPropagation();
    this.isDragOver.set(false);
  }

  onDrop(event: DragEvent): void {
    event.preventDefault();
    event.stopPropagation();
    this.isDragOver.set(false);
    
    const files = event.dataTransfer?.files;
    if (files && files.length > 0) {
      this.handleFile(files[0]);
    }
  }

  onFileSelected(event: Event): void {
    const input = event.target as HTMLInputElement;
    if (input.files && input.files.length > 0) {
      this.handleFile(input.files[0]);
    }
  }

  triggerFileInput(): void {
    this.fileInput.nativeElement.click();
  }

  private handleFile(file: File): void {
    if (!file.type.startsWith('image/')) {
      this.error.set('Veuillez sélectionner un fichier image valide');
      return;
    }

    this.selectedFile.set(file);
    this.error.set(null);
    this.resultImage.set(null);
    this.detections.set([]);

    const reader = new FileReader();
    reader.onload = (e) => {
      this.previewUrl.set(e.target?.result as string);
    };
    reader.readAsDataURL(file);
  }

  analyzeImage(): void {
    const file = this.selectedFile();
    if (!file) {
      this.error.set('Veuillez sélectionner une image');
      return;
    }

    this.isLoading.set(true);
    this.error.set(null);
    const startTime = performance.now();

    const formData = new FormData();
    formData.append('image', file);

    this.http.post<PredictionResult>(`${this.apiUrl}/predict`, formData).subscribe({
      next: (result) => {
        this.analysisTime.set(Math.round(performance.now() - startTime));
        if (result.success) {
          this.resultImage.set(result.image);
          this.detections.set(result.detections);
        } else {
          this.error.set(result.error || 'Erreur lors de l\'analyse');
        }
        this.isLoading.set(false);
      },
      error: (err) => {
        this.error.set(err.error?.error || 'Erreur de connexion au serveur');
        this.isLoading.set(false);
        this.analysisTime.set(null);
      }
    });
  }

  resetAnalysis(): void {
    this.selectedFile.set(null);
    this.previewUrl.set(null);
    this.resultImage.set(null);
    this.detections.set([]);
    this.error.set(null);
    this.analysisTime.set(null);
    if (this.fileInput) {
      this.fileInput.nativeElement.value = '';
    }
  }

  getConfidenceClass(confidence: number): string {
    if (confidence >= 0.8) return 'high';
    if (confidence >= 0.5) return 'medium';
    return 'low';
  }

  getClassIcon(className: string): string {
    const icons: { [key: string]: string } = {
      'Caries': '🦷',
      'Crown': '👑',
      'Filling': '🔵',
      'Implant': '🔩',
      'Malaligned': '↔️',
      'Mandibular Canal': '〰️',
      'Missing teeth': '⭕',
      'Periapical lesion': '⚠️',
      'Retained root': '📍',
      'Root Canal Treatment': '💉',
      'Root Piece': '📌',
      'croen': '👑',
      'impacted tooth': '⬇️',
      'maxillary sinus': '🫁'
    };
    return icons[className] || '🔍';
  }
}

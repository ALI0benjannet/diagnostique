import { Injectable, signal } from '@angular/core';

export type Language = 'en' | 'fr' | 'ar';

export interface Translations {
  [key: string]: {
    [key in Language]: string;
  };
}

@Injectable({
  providedIn: 'root'
})
export class TranslationService {
  private currentLanguage = signal<Language>('fr');

  // Class names translations
  private classTranslations: Translations = {
    'Crown': { en: 'Crown', fr: 'Couronne', ar: 'التاج' },
    'Crowns': { en: 'Crowns', fr: 'Couronnes', ar: 'التيجان' },
    'Caries': { en: 'Caries', fr: 'Caries', ar: 'التسوس' },
    'Fractured Teeth': { en: 'Fractured Teeth', fr: 'Dents Cassées', ar: 'الأسنان المكسورة' },
    'Healthy Teeth': { en: 'Healthy Teeth', fr: 'Dents Saines', ar: 'الأسنان السليمة' },
    'Impacted teeth': { en: 'Impacted teeth', fr: 'Dents Incluses', ar: 'الأسنان المطمورة' },
    // Lower/singular form sometimes returned by the model/UI
    'impacted tooth': { en: 'Impacted tooth', fr: 'Dent Incluse', ar: 'السن المطمور' },
    'Impacted tooth': { en: 'Impacted tooth', fr: 'Dent Incluse', ar: 'السن المطمور' },
    'Infection': { en: 'Infection', fr: 'Infection', ar: 'العدوى' },
    'BDC-BDR': { en: 'BDC-BDR', fr: 'BDC-BDR', ar: 'BDC-BDR' },
    'Filling': { en: 'Filling', fr: 'Obturation', ar: 'الحشوة' },
    'Fillings': { en: 'Fillings', fr: 'Obturations', ar: 'الحشوات' },
    'Missing teeth': { en: 'Missing teeth', fr: 'Dents Manquantes', ar: 'الأسنان المفقودة' },
    'Root Canal Treatment': { en: 'Root Canal Treatment', fr: 'Traitement de Canal', ar: 'علاج قناة الجذر' },
    'Root Canal Treatments': { en: 'Root Canal Treatments', fr: 'Traitements de Canal', ar: 'علاجات قناة الجذر' },
    'Root Piece': { en: 'Root Piece', fr: 'Fragment de Racine', ar: 'قطعة جذر' },
    'Root Pieces': { en: 'Root Pieces', fr: 'Fragments de Racine', ar: 'قطع الجذور' },
    'Mandibular Canal': { en: 'Mandibular Canal', fr: 'Canal Mandibulaire', ar: 'القناة الفكية السفلية' },
    'maxillary sinus': { en: 'maxillary sinus', fr: 'Sinus maxillaire', ar: 'الجيب الفكي العلوي' },
  };

  // UI texts translations
  private uiTranslations: Translations = {
    'Upload Radiograph': { en: 'Upload Radiograph', fr: 'Upload Radiographie', ar: 'تحميل صورة إشعاعية' },
    'Drag or select an image': { en: 'Drag or select an image', fr: 'Glissez-déposez ou sélectionnez une image', ar: 'اسحب أو حدد صورة' },
    'Click or drag a dental radiograph here': { en: 'Click or drag a dental radiograph here', fr: 'Cliquez ou glissez une radiographie dentaire ici', ar: 'انقر أو اسحب صورة إشعاعية سنية هنا' },
    'Supported formats': { en: 'Supported formats: JPG, PNG, DICOM', fr: 'Formats supportés: JPG, PNG, DICOM', ar: 'الصيغ المدعومة: JPG, PNG, DICOM' },
    'Server Connected': { en: 'Server Connected', fr: 'Serveur Connecté', ar: 'الخادم متصل' },
    'Server Disconnected': { en: 'Server Disconnected', fr: 'Serveur Déconnecté', ar: 'الخادم غير متصل' },
    'Checking...': { en: 'Checking...', fr: 'Vérification...', ar: 'جاري التحقق...' },
    'Analysis Results': { en: 'Analysis Results', fr: 'Résultats d\'Analyse', ar: 'نتائج التحليل' },
    'Total Detections': { en: 'Total Detections', fr: 'Détections Totales', ar: 'إجمالي الكشوفات' },
    'Average Confidence': { en: 'Average Confidence', fr: 'Confiance Moyenne', ar: 'متوسط الثقة' },
    'Detection': { en: 'Detection', fr: 'Détection', ar: 'كشف' },
    'Confidence': { en: 'Confidence', fr: 'Confiance', ar: 'الثقة' },
    'Analyze': { en: 'Analyze', fr: 'Analyser', ar: 'تحليل' },
    'Analyzing...': { en: 'Analyzing...', fr: 'Analyse en cours...', ar: 'جاري التحليل...' },
    'Clear': { en: 'Clear', fr: 'Effacer', ar: 'مسح' },
    'Analysis time': { en: 'Analysis time', fr: 'Temps d\'analyse', ar: 'وقت التحليل' },
    'ms': { en: 'ms', fr: 'ms', ar: 'مللي ثانية' },
    'Intelligent Radiographic Analysis': { en: 'Intelligent Radiographic Analysis', fr: 'Analyse Radiographique Intelligente', ar: 'التحليل الإشعاعي الذكي' },
    'Dental AI': { en: 'Dental AI', fr: 'Dental AI', ar: 'الذكاء الاصطناعي السني' },
    'Language': { en: 'Language', fr: 'Langue', ar: 'اللغة' },
    'English': { en: 'English', fr: 'Anglais', ar: 'الإنجليزية' },
    'French': { en: 'French', fr: 'Français', ar: 'الفرنسية' },
    'Arabic': { en: 'Arabic', fr: 'Arabe', ar: 'العربية' },
    'Detection Details': { en: 'Detection Details', fr: 'Détails des Détections', ar: 'تفاصيل الكشف' },
    'Complete list of identified elements': { en: 'Complete list of identified elements', fr: 'Liste complète des éléments identifiés', ar: 'قائمة كاملة بالعناصر المحددة' },
    'No analysis performed': { en: 'No analysis performed', fr: 'Aucune analyse effectuée', ar: 'لم يتم إجراء أي تحليل' },
    'Upload a radiograph and click "Analyze"': { en: 'Upload a radiograph and click "Analyze"', fr: 'Uploadez une radiographie et cliquez sur "Analyser"', ar: 'حمل صورة إشعاعية وانقر على "تحليل"' },
    'AI analysis in progress...': { en: 'AI analysis in progress...', fr: 'Analyse IA en cours...', ar: 'جاري تحليل الذكاء الاصطناعي...' },
    'The model is examining the radiograph': { en: 'The model is examining the radiograph', fr: 'Le modèle examine la radiographie', ar: 'يفحص النموذج الصورة الإشعاعية' },
    'Summary by Category': { en: 'Summary by Category', fr: 'Résumé par Catégorie', ar: 'الملخص حسب الفئة' },
    'Types Detected': { en: 'Types Detected', fr: 'Types Détectés', ar: 'الأنواع المكتشفة' },
    'Detection and annotations': { en: 'Detection and annotations', fr: 'Détection et annotations', ar: 'الكشف والتعليقات التوضيحية' },
    'Dropzone aria': { en: 'Dropzone for image upload', fr: 'Zone de dépôt pour upload d\'image', ar: 'منطقة سحب لرفع الصورة' },
    'Preview Image': { en: 'Preview Image', fr: 'Aperçu de l\'image', ar: 'معاينة الصورة' },
    'Analysis Result': { en: 'Analysis Result', fr: 'Résultat de l\'analyse', ar: 'نتيجة التحليل' },
    'Footer Text': { en: 'Dental AI Detector • Powered by YOLO v11', fr: 'Dental AI Detector • Propulsé par YOLO v11', ar: 'الكاشف السني • مدعوم بـ YOLO v11' },
  };

  constructor() {
    // Load saved language preference from localStorage
    const saved = localStorage.getItem('app-language') as Language | null;
    if (saved && (saved === 'en' || saved === 'fr' || saved === 'ar')) {
      this.currentLanguage.set(saved);
    }
  }

  getCurrentLanguage() {
    return this.currentLanguage;
  }

  setLanguage(lang: Language) {
    this.currentLanguage.set(lang);
    localStorage.setItem('app-language', lang);
  }

  translate(key: string): string {
    const lang = this.currentLanguage();
    const normalizedKey = key?.trim();
    const translation = this.classTranslations[normalizedKey] || this.uiTranslations[normalizedKey];
    if (translation) {
      return translation[lang];
    }
    // Fallback: return the key as-is if not found
    return normalizedKey;
  }

  // Translate detection class names
  translateDetection(detection: any): any {
    return {
      ...detection,
      class: this.translate(detection.class)
    };
  }

  // Translate array of detections
  translateDetections(detections: any[]): any[] {
    return detections.map(det => this.translateDetection(det));
  }
}

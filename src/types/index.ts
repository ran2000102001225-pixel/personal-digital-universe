export interface WritingTool {
  id: number;
  name: string;
  description: string;
  link: string;
  image: string;
}

export interface WritingPlatform {
  id: number;
  name: string;
  description: string;
  link: string;
  image: string;
}

export interface WritingSkill {
  id: number;
  title: string;
  content: string;
}

export interface EbookResource {
  id: number;
  name: string;
  description: string;
  link: string;
  image: string;
}

export interface LanguageResource {
  id: number;
  title: string;
  description: string;
  link: string;
  image: string;
}

export interface Language {
  id: number;
  name: string;
  flag: string;
  description: string;
  level: string;
  resources: LanguageResource[];
  tips: string[];
}

export interface LearningTip {
  id: number;
  title: string;
  content: string;
}

export interface Note {
  id: number;
  title: string;
  content: string;
  created_at: string;
  updated_at: string;
}

export interface Sticker {
  id: number;
  content: string;
  color: string;
}

export interface Category {
  id: string;
  name: string;
  icon: string;
  description: string;
  image: string;
  link: string;
}

export interface SearchEngine {
  id: string;
  name: string;
  url: string;
}

export interface FinanceBasic {
  id: number;
  title: string;
  content: string;
}

export interface StockPlatform {
  id: number;
  name: string;
  description: string;
  link: string;
  image: string;
}

export interface InvestmentTool {
  id: number;
  name: string;
  description: string;
  link: string;
  image: string;
}

export interface MacTool {
  id: number;
  name: string;
  description: string;
  link: string;
  category: string;
}

export interface OnlineResource {
  id: number;
  name: string;
  description: string;
  link: string;
  category: string;
}

export interface AppDevStep {
  id: number;
  title: string;
  content: string;
}

export interface WerewolfGame {
  id: number;
  name: string;
  type: string;
  description: string;
  link: string;
  play_link: string;
  image: string;
  playable: boolean;
}

export interface Podcast {
  id: number;
  name: string;
  description: string;
  link: string;
  image: string;
  category: string;
}

export interface Movie {
  id: number;
  title: string;
  description: string;
  link: string;
  image: string;
  category: string;
}

export interface Game {
  id: number;
  name: string;
  description: string;
  link: string;
  image: string;
  category: string;
}

export interface TravelSpot {
  id: number;
  name: string;
  description: string;
  link: string;
  image: string;
  country: string;
}

export interface VarietyShow {
  id: number;
  name: string;
  description: string;
  link: string;
  image: string;
  region: string;
}

export interface ScriptKillGame {
  id: number;
  name: string;
  type: string;
  description: string;
  difficulty: string;
  image: string;
}

export interface CookingRecipe {
  id: number;
  name: string;
  description: string;
  link: string;
  image: string;
  category: string;
}

export interface ProgrammingResource {
  id: number;
  name: string;
  description: string;
  link: string;
  image: string;
  category: string;
}

export interface BlogPost {
  id: number;
  title: string;
  content: string;
  date: string;
}

export interface FreelancePlatform {
  id: number;
  name: string;
  description: string;
  link: string;
  image: string;
}

export interface FeminismResource {
  id: number;
  title: string;
  description: string;
  link: string;
  type: string;
}

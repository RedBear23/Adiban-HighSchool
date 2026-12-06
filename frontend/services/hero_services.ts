import { api } from "./api";
import type { HeroSlide } from "@/types/hero";

export async function getHeroSlides(): Promise<HeroSlide[]> {
  const response = await api.get<HeroSlide[]>("/hero/");

  return response.data;
}

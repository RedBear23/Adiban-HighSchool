export interface HeroAction {
  label: string;
  href: string;
}

export interface HeroSlide {
  id: number;
  image: string;
  title: string;
  description: string;
  primary_actions: HeroAction;
  secondary_action: HeroAction;
  order: number;
}

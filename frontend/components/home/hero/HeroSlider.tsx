
"use client";

import Autoplay from "embla-carousel-autoplay";
import { RefreshCw } from "lucide-react";
import { useCallback, useEffect, useMemo, useRef, useState } from "react";

import {
  Carousel,
  type CarouselApi,
  CarouselContent,
  CarouselItem,
  CarouselNext,
  CarouselPrevious,
} from "@/components/ui/carousel";

import { getHeroSlides } from "@/services/hero_services";
import type { HeroSlide as HeroSlideData } from "@/types/hero";

import HeroSlide from "./HeroSlide";
import HeroSliderSkeleton from "./HeroSliderSkeleton";

export default function HeroSlider() {
  const [api, setApi] = useState<CarouselApi>();
  const [activeIndex, setActiveIndex] = useState(0);
  const [slides, setSlides] = useState<HeroSlideData[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [hasError, setHasError] = useState(false);

  const isMounted = useRef(false);

  // دریافت اسلایدها از بک‌اند
  const loadSlides = useCallback(async () => {
    setIsLoading(true);
    setHasError(false);

    try {
      const data = await getHeroSlides();

      if (isMounted.current) {
        setSlides(data);
      }
    } catch (error) {
      console.error("Failed to load hero slides:", error);

      if (isMounted.current) {
        setHasError(true);
      }
    } finally {
      if (isMounted.current) {
        setIsLoading(false);
      }
    }
  }, []);

  useEffect(() => {
    isMounted.current = true;
    loadSlides();

    return () => {
      isMounted.current = false;
    };
  }, [loadSlides]);

  // ساخت نمونه Autoplay با فاصله زمانی ۱۰ ثانیه
  const autoplay = useMemo(
    () =>
      Autoplay({
        delay: 10000,
        stopOnInteraction: false,
      }),
    [],
  );

  // هماهنگ نگه داشتن نقطه فعال با اسلاید فعلی
  useEffect(() => {
    if (!api) return;

    const updateActiveIndex = () => {
      setActiveIndex(api.selectedScrollSnap());
    };

    updateActiveIndex();

    api.on("select", updateActiveIndex);
    api.on("reInit", updateActiveIndex);

    return () => {
      api.off("select", updateActiveIndex);
      api.off("reInit", updateActiveIndex);
    };
  }, [api]);

  // وضعیت بارگذاری
  if (isLoading) {
    return <HeroSliderSkeleton />;
  }

  // وضعیت خطا
  if (hasError) {
    return (
      <div className="flex h-105 flex-col items-center justify-center gap-4 rounded-b-2xl bg-muted px-6 text-center sm:h-120 lg:h-130">
        <p className="text-sm font-medium text-foreground sm:text-base">
          دریافت اطلاعات با مشکل مواجه شد.
        </p>

        <button
          type="button"
          onClick={loadSlides}
          className="inline-flex items-center gap-2 rounded-xl bg-primary px-5 py-2.5 text-sm font-medium text-primary-foreground transition-colors hover:bg-primary-hover"
        >
          <RefreshCw className="size-4" />
          تلاش مجدد
        </button>
      </div>
    );
  }

  // در صورت نبود اسلاید فعال، هیرو نمایش داده نمی‌شود
  if (slides.length === 0) {
    return null;
  }

  return (
    <Carousel
      dir="rtl"
      setApi={setApi}
      opts={{
        direction: "rtl",
        loop: true,
      }}
      plugins={[autoplay]}
      className="w-full"
    >
      <CarouselContent className="ml-0">
        {slides.map((slide) => (
          <CarouselItem key={slide.id} className="pl-0">
            <HeroSlide slide={slide} />
          </CarouselItem>
        ))}
      </CarouselContent>

      {/* دکمه‌های جابه‌جایی */}
      <CarouselPrevious
        aria-label="تصویر قبلی"
        className="right-4 left-auto border-white/30 bg-black/25 text-white shadow-sm backdrop-blur-md hover:border-white hover:bg-primary hover:text-white sm:right-6"
      />

      <CarouselNext
        aria-label="تصویر بعدی"
        className="left-4 right-auto border-white/30 bg-black/25 text-white shadow-sm backdrop-blur-md hover:border-white hover:bg-primary hover:text-white sm:left-6"
      />

      {/* انتخاب مستقیم تصویر */}
      <div
        role="group"
        aria-label="انتخاب تصویر"
        className="absolute bottom-5 left-1/2 z-10 flex -translate-x-1/2 items-center gap-2"
      >
        {slides.map((slide, index) => (
          <button
            key={slide.id}
            type="button"
            aria-label={`رفتن به تصویر ${index + 1}`}
            aria-current={activeIndex === index ? "true" : undefined}
            onClick={() => api?.scrollTo(index)}
            className={`h-2.5 rounded-full transition-all duration-300 ${
              activeIndex === index
                ? "w-7 bg-primary"
                : "w-2.5 bg-white/65 hover:bg-white"
            }`}
          />
        ))}
      </div>
    </Carousel>
  );
}

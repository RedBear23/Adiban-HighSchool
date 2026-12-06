
export default function HeroSliderSkeleton() {
  return (
    <div
      role="status"
      aria-label="در حال بارگذاری اسلایدها"
      aria-busy="true"
      className="relative h-105 animate-pulse overflow-hidden rounded-b-2xl bg-muted sm:h-120 lg:h-130"
    >
      <div className="absolute inset-0 flex items-center">
        <div className="w-full max-w-2xl space-y-5 px-6 pb-10 sm:px-10 lg:px-14">
          {/* عنوان */}
          <div className="h-9 w-3/4 rounded-lg bg-border sm:h-11" />

          {/* توضیحات */}
          <div className="space-y-3">
            <div className="h-4 w-full rounded-md bg-border" />
            <div className="h-4 w-5/6 rounded-md bg-border" />
            <div className="h-4 w-2/3 rounded-md bg-border" />
          </div>

          {/* دکمه‌ها */}
          <div className="flex gap-3 pt-3">
            <div className="h-11 w-28 rounded-xl bg-border" />
            <div className="h-11 w-28 rounded-xl bg-border" />
          </div>
        </div>
      </div>

      {/* نشانگرهای اسلاید */}
      <div className="absolute bottom-5 left-1/2 flex -translate-x-1/2 gap-2">
        <div className="h-2.5 w-7 rounded-full bg-border" />
        <div className="h-2.5 w-2.5 rounded-full bg-border" />
        <div className="h-2.5 w-2.5 rounded-full bg-border" />
      </div>
    </div>
  );
}

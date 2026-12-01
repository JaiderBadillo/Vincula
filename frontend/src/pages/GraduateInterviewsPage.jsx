import GraduatePageHero from '../components/dashboard/GraduatePageHero.jsx';
import GraduatePortalLayout from '../components/dashboard/GraduatePortalLayout.jsx';
import InterviewCalendar from '../components/common/InterviewCalendar.jsx';
import { graduatePhotos } from '../data/graduateImages.js';

export default function GraduateInterviewsPage() {
  return (
    <GraduatePortalLayout activePage="interviews">
      <main className="mx-auto w-full max-w-7xl space-y-6 px-5 pb-16 pt-8 sm:px-8 lg:px-10">
        <GraduatePageHero
          photo={graduatePhotos.postulaciones}
          title="Mis entrevistas"
          subtitle="Las citas que te han propuesto las empresas, con su enlace o lugar y una nota que compartes con la empresa."
        />
        <InterviewCalendar viewer="egresado" />
      </main>
    </GraduatePortalLayout>
  );
}

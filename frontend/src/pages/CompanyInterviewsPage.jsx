import CompanyPageHero from '../components/company/CompanyPageHero.jsx';
import CompanyPortalLayout from '../components/company/CompanyPortalLayout.jsx';
import InterviewCalendar from '../components/common/InterviewCalendar.jsx';
import { companyPhotos } from '../data/companyImages.js';

export default function CompanyInterviewsPage() {
  return (
    <CompanyPortalLayout activePage="recruiter-entrevistas" role="recruiter">
      <main className="mx-auto w-full max-w-7xl space-y-6 px-5 pb-20 pt-8 sm:px-8">
        <CompanyPageHero
          photo={companyPhotos.reclutadores}
          title="Mis entrevistas"
          subtitle="Las entrevistas programadas con candidatos, con el enlace de la reunión y una nota que comparte la empresa con el egresado."
        />
        <InterviewCalendar viewer="empresa" />
      </main>
    </CompanyPortalLayout>
  );
}

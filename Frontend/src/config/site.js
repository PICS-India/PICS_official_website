                                                     
                                                                           

export const SITE = {
  name: 'PICS',
  fullName: 'Policy Impact Challenge Series',
  organisation: 'The Indian Netizens',
  research_centre: 'Governance & Public Policy Research Centre (GPPRC)',
  tagline: 'Learn. Analyze. Impact.',
  descriptor: 'Capacity-building initiative for young Indians',
                                        
  cohort: { name: 'Fourth Cohort', dates: '11–17 November 2026' },
                                                              
                                                                                       
  registrationUrl: '',
  linkedinUrl: '',
  contactEmail: '',
                                                                              
                                                            
  hindiUrl: '',
};

                                                                    
export function registerLinkProps() {
  return SITE.registrationUrl
    ? { href: SITE.registrationUrl, target: '_blank', rel: 'noopener noreferrer' }
    : { to: '/#register' };
}

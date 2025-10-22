"""
Email Generator for LocalBiz Connect Pro
Creates personalized outreach emails based on business digital presence
"""

from typing import Dict, Optional


class EmailGenerator:
    def __init__(self, your_name: str = "Ilya Movshin", your_title: str = "IT Student & Web Developer"):
        self.your_name = your_name
        self.your_title = your_title
    
    def generate_email(self, business: Dict, custom_message: Optional[str] = None) -> Dict:
        """
        Generate personalized email based on business's digital presence
        
        Args:
            business: Business dictionary with website_status, name, etc.
            custom_message: Optional custom message to include
        
        Returns:
            Dict with 'subject', 'body', 'tone' keys
        """
        name = business.get('name', 'Business')
        location = business.get('location', 'your area')
        website_status = business.get('website_status', 'Unknown')
        health_score = business.get('health_score', 0)
        flags = business.get('flags', [])
        
        # Generate email based on website status
        if website_status == 'No Website':
            return self._generate_no_website_email(name, location, custom_message)
        elif website_status == 'Outdated':
            return self._generate_outdated_email(name, location, flags, custom_message)
        elif website_status == 'Slightly Outdated':
            return self._generate_improvement_email(name, location, flags, custom_message)
        elif website_status == 'Inaccessible':
            return self._generate_inaccessible_email(name, location, custom_message)
        else:
            return self._generate_general_email(name, location, custom_message)
    
    def _generate_no_website_email(self, name: str, location: str, custom_msg: Optional[str]) -> Dict:
        """Email for businesses without a website"""
        subject = f"Help {name} Get Online"
        
        body = f"""Hi {name} team,

My name is {self.your_name}, and I'm a {self.your_title} based in {location}. I noticed that {name} doesn't currently have a website, and I wanted to reach out.

In today's digital world, having an online presence can really help local businesses grow. I specialize in creating affordable, modern websites for small businesses — sites that look great, work on mobile devices, and are easy to maintain.

I'd love to help {name} establish a professional online presence. Whether it's a simple landing page or a full website, I can work within your budget and have something up and running quickly.

{custom_msg if custom_msg else "Would you be open to a quick chat about how I could help {name}?"}

Looking forward to hearing from you!

Best regards,
{self.your_name}
{self.your_title}"""
        
        return {
            'subject': subject,
            'body': body,
            'tone': 'friendly_proactive'
        }
    
    def _generate_outdated_email(self, name: str, location: str, flags: list, custom_msg: Optional[str]) -> Dict:
        """Email for businesses with outdated websites"""
        subject = f"Quick Website Upgrade for {name}"
        
        # Build issue description
        issues = []
        if any('SSL' in flag or 'HTTP' in flag for flag in flags):
            issues.append("lacks SSL security (HTTPS)")
        if any('mobile' in flag.lower() for flag in flags):
            issues.append("isn't mobile-friendly")
        if any('slow' in flag.lower() for flag in flags):
            issues.append("has slow load times")
        if any('broken' in flag.lower() for flag in flags):
            issues.append("has some broken links")
        
        issues_text = ", ".join(issues) if issues else "could use some modern updates"
        
        body = f"""Hi {name} team,

My name is {self.your_name}, and I'm a {self.your_title} in {location}. I came across your website recently, and I noticed it {issues_text}.

I specialize in helping local businesses modernize their websites — making them secure, mobile-friendly, and fast-loading. These updates not only improve user experience but can also help with search engine rankings and customer trust.

I'd love to offer my services to help bring {name}'s website up to current standards. I work affordably with local businesses and can typically complete updates quickly without disrupting your operations.

{custom_msg if custom_msg else "Would you be interested in discussing how I could help improve your online presence?"}

Best regards,
{self.your_name}
{self.your_title}"""
        
        return {
            'subject': subject,
            'body': body,
            'tone': 'helpful_consultant'
        }
    
    def _generate_improvement_email(self, name: str, location: str, flags: list, custom_msg: Optional[str]) -> Dict:
        """Email for businesses with slightly outdated websites"""
        subject = f"Website Enhancement Ideas for {name}"
        
        # Build specific suggestions
        suggestions = []
        if any('SSL' in flag or 'HTTP' in flag for flag in flags):
            suggestions.append("adding SSL security")
        if any('mobile' in flag.lower() for flag in flags):
            suggestions.append("optimizing for mobile devices")
        if any('meta' in flag.lower() or 'SEO' in flag for flag in flags):
            suggestions.append("improving SEO")
        if any('slow' in flag.lower() for flag in flags):
            suggestions.append("speeding up load times")
        
        suggestions_text = ", ".join(suggestions) if suggestions else "some modern enhancements"
        
        body = f"""Hi {name} team,

My name is {self.your_name}, and I'm a {self.your_title} based in {location}. I recently checked out your website and think it has great potential!

I noticed a few areas where some updates could really enhance your online presence — things like {suggestions_text}. These improvements can help attract more customers and improve your site's performance.

I work with local businesses in {location} to help them optimize their websites affordably. I'd be happy to discuss some ideas that could benefit {name}.

{custom_msg if custom_msg else "Would you be open to a brief conversation about potential improvements?"}

Best regards,
{self.your_name}
{self.your_title}"""
        
        return {
            'subject': subject,
            'body': body,
            'tone': 'collaborative'
        }
    
    def _generate_inaccessible_email(self, name: str, location: str, custom_msg: Optional[str]) -> Dict:
        """Email for businesses with inaccessible websites"""
        subject = f"Website Issue Alert for {name}"
        
        body = f"""Hi {name} team,

My name is {self.your_name}, and I'm a {self.your_title} in {location}. I tried visiting your website recently but encountered some technical issues accessing it.

Website downtime or access problems can significantly impact your business, as potential customers may not be able to find information about your services or contact you.

I specialize in website diagnostics and maintenance for local businesses. I'd be happy to help investigate what might be causing the issue and get your site back online quickly.

{custom_msg if custom_msg else "Would you like me to take a look and see how I can help?"}

Best regards,
{self.your_name}
{self.your_title}"""
        
        return {
            'subject': subject,
            'body': body,
            'tone': 'urgent_helpful'
        }
    
    def _generate_general_email(self, name: str, location: str, custom_msg: Optional[str]) -> Dict:
        """General email for businesses with modern websites"""
        subject = f"IT & Web Services for {name}"
        
        body = f"""Hi {name} team,

My name is {self.your_name}, and I'm a {self.your_title} based in {location}. I'm reaching out to local businesses to offer my services in web development, IT support, and digital presence optimization.

While your current website looks good, I wanted to introduce myself in case you ever need:
• Website updates or new features
• Technical support or maintenance
• SEO optimization
• Additional digital services

I work affordably with local businesses and would love to be a resource for {name} if you ever need IT or web assistance.

{custom_msg if custom_msg else "Feel free to reach out anytime if you'd like to discuss how I can help!"}

Best regards,
{self.your_name}
{self.your_title}"""
        
        return {
            'subject': subject,
            'body': body,
            'tone': 'professional_intro'
        }
    
    def generate_bulk_emails(self, businesses: list) -> list:
        """Generate emails for multiple businesses"""
        emails = []
        for business in businesses:
            email = self.generate_email(business)
            email['business_id'] = business.get('id')
            email['business_name'] = business.get('name')
            emails.append(email)
        return emails
    
    def preview_email_html(self, email: Dict) -> str:
        """Generate HTML preview of email"""
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; line-height: 1.6; max-width: 600px; margin: 20px; }}
                .subject {{ font-weight: bold; font-size: 16px; margin-bottom: 10px; color: #333; }}
                .body {{ white-space: pre-wrap; color: #555; }}
                .metadata {{ margin-top: 20px; padding: 10px; background: #f5f5f5; border-radius: 5px; font-size: 12px; color: #777; }}
            </style>
        </head>
        <body>
            <div class="subject">Subject: {email['subject']}</div>
            <div class="body">{email['body']}</div>
            <div class="metadata">
                Tone: {email['tone']} | Generated by LocalBiz Connect Pro
            </div>
        </body>
        </html>
        """
        return html


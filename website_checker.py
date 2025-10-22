"""
Website Health Checker for LocalBiz Connect Pro
Analyzes websites for outdatedness and technical issues
"""

import requests
from bs4 import BeautifulSoup
from datetime import datetime
from typing import Dict, List
import time
from urllib.parse import urlparse, urljoin


class WebsiteChecker:
    def __init__(self, timeout: int = 10):
        self.timeout = timeout
        self.headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
    
    def check_website_health(self, url: str) -> Dict:
        """
        Comprehensive website health check
        
        Returns:
            Dict with keys: url, score, status, flags, details
        """
        if not url:
            return {
                'url': None,
                'score': 0,
                'status': 'No Website',
                'flags': [],
                'details': {}
            }
        
        # Ensure URL has protocol
        if not url.startswith(('http://', 'https://')):
            url = 'https://' + url
        
        score = 100
        flags = []
        details = {}
        
        try:
            # Measure load time
            start_time = time.time()
            response = requests.get(url, headers=self.headers, timeout=self.timeout, allow_redirects=True)
            load_time = time.time() - start_time
            
            details['load_time'] = round(load_time, 2)
            details['status_code'] = response.status_code
            details['final_url'] = response.url
            
            # Check if response is successful
            if response.status_code >= 400:
                score -= 30
                flags.append(f"HTTP Error {response.status_code}")
            
            # Parse HTML
            html = response.text
            soup = BeautifulSoup(html, 'html.parser')
            
            # 1. SSL Check (HTTPS)
            ssl_score, ssl_flags = self._check_ssl(response.url)
            score += ssl_score
            flags.extend(ssl_flags)
            
            # 2. Mobile Support
            mobile_score, mobile_flags = self._check_mobile_support(soup)
            score += mobile_score
            flags.extend(mobile_flags)
            
            # 3. Old HTML patterns
            html_score, html_flags = self._check_html_quality(soup)
            score += html_score
            flags.extend(html_flags)
            
            # 4. Last Modified Header
            mod_score, mod_flags = self._check_last_modified(response)
            score += mod_score
            flags.extend(mod_flags)
            
            # 5. Page Load Speed
            speed_score, speed_flags = self._check_load_speed(load_time)
            score += speed_score
            flags.extend(speed_flags)
            
            # 6. Meta tags & SEO basics
            meta_score, meta_flags = self._check_meta_tags(soup)
            score += meta_score
            flags.extend(meta_flags)
            
            # 7. Broken links (sample check)
            links_score, links_flags = self._check_broken_links(soup, response.url)
            score += links_score
            flags.extend(links_flags)
            
            # 8. Detect old CMS versions
            cms_score, cms_flags = self._check_cms_version(soup, html)
            score += cms_score
            flags.extend(cms_flags)
            
            # Ensure score stays within bounds
            score = max(0, min(100, score))
            
            # Determine status based on score
            if score >= 80:
                status = "Modern"
            elif score >= 50:
                status = "Slightly Outdated"
            else:
                status = "Outdated"
            
            return {
                'url': url,
                'score': score,
                'status': status,
                'flags': flags,
                'details': details
            }
            
        except requests.exceptions.Timeout:
            return {
                'url': url,
                'score': 0,
                'status': 'Inaccessible',
                'flags': ['Connection timeout'],
                'details': {}
            }
        except requests.exceptions.SSLError:
            return {
                'url': url,
                'score': 20,
                'status': 'Outdated',
                'flags': ['SSL Certificate Error'],
                'details': {}
            }
        except requests.exceptions.ConnectionError:
            return {
                'url': url,
                'score': 0,
                'status': 'Inaccessible',
                'flags': ['Cannot connect to server'],
                'details': {}
            }
        except Exception as e:
            return {
                'url': url,
                'score': 0,
                'status': 'Inaccessible',
                'flags': [f'Error: {str(e)[:50]}'],
                'details': {}
            }
    
    def _check_ssl(self, url: str) -> tuple:
        """Check if website uses HTTPS"""
        if url.startswith('http://'):
            return (-25, ['No SSL (HTTP only)'])
        return (0, [])
    
    def _check_mobile_support(self, soup: BeautifulSoup) -> tuple:
        """Check for mobile viewport meta tag"""
        viewport = soup.find('meta', attrs={'name': 'viewport'})
        if not viewport:
            return (-15, ['No mobile viewport'])
        return (0, [])
    
    def _check_html_quality(self, soup: BeautifulSoup) -> tuple:
        """Check for outdated HTML patterns"""
        flags = []
        score = 0
        
        # Check for old tags
        if soup.find('font'):
            score -= 10
            flags.append('Old <font> tags detected')
        
        if soup.find('center'):
            score -= 5
            flags.append('Old <center> tags detected')
        
        # Check for table-based layouts (vs proper semantic HTML)
        tables = soup.find_all('table')
        if len(tables) > 5:
            score -= 8
            flags.append('Possible table-based layout')
        
        # Check for inline styles (excessive)
        inline_styles = soup.find_all(style=True)
        if len(inline_styles) > 20:
            score -= 7
            flags.append('Excessive inline styles')
        
        return (score, flags)
    
    def _check_last_modified(self, response: requests.Response) -> tuple:
        """Check Last-Modified header"""
        last_modified = response.headers.get('Last-Modified')
        if last_modified:
            try:
                # Parse date
                date = datetime.strptime(last_modified, "%a, %d %b %Y %H:%M:%S %Z")
                days_old = (datetime.now() - date).days
                
                if days_old > 730:  # 2 years
                    return (-15, [f'Not updated in {days_old} days'])
                elif days_old > 365:  # 1 year
                    return (-8, [f'Last update {days_old} days ago'])
            except:
                pass
        
        return (0, [])
    
    def _check_load_speed(self, load_time: float) -> tuple:
        """Check page load speed"""
        if load_time > 5:
            return (-15, ['Very slow load time (>5s)'])
        elif load_time > 3:
            return (-8, ['Slow load time (>3s)'])
        return (0, [])
    
    def _check_meta_tags(self, soup: BeautifulSoup) -> tuple:
        """Check for basic SEO meta tags"""
        flags = []
        score = 0
        
        # Check for description
        if not soup.find('meta', attrs={'name': 'description'}):
            score -= 5
            flags.append('Missing meta description')
        
        # Check for title
        if not soup.find('title') or not soup.find('title').string:
            score -= 5
            flags.append('Missing or empty title tag')
        
        return (score, flags)
    
    def _check_broken_links(self, soup: BeautifulSoup, base_url: str) -> tuple:
        """Check for broken external links (sample only)"""
        links = soup.find_all('a', href=True)
        external_links = []
        
        for link in links[:10]:  # Check first 10 only
            href = link['href']
            if href.startswith('http'):
                external_links.append(href)
        
        broken_count = 0
        for link in external_links[:5]:  # Test max 5
            try:
                r = requests.head(link, timeout=3, allow_redirects=True)
                if r.status_code >= 400:
                    broken_count += 1
            except:
                broken_count += 1
        
        if broken_count >= 3:
            return (-10, [f'{broken_count} broken links detected'])
        elif broken_count >= 1:
            return (-5, [f'{broken_count} broken link(s)'])
        
        return (0, [])
    
    def _check_cms_version(self, soup: BeautifulSoup, html: str) -> tuple:
        """Detect CMS and check for old versions"""
        flags = []
        score = 0
        
        # WordPress detection
        if 'wp-content' in html or soup.find('meta', attrs={'name': 'generator', 'content': lambda x: x and 'WordPress' in x}):
            generator = soup.find('meta', attrs={'name': 'generator'})
            if generator and 'content' in generator.attrs:
                version = generator['content']
                # Check if old version mentioned (simplified)
                if any(old in version for old in ['3.', '4.', '5.0', '5.1', '5.2']):
                    score -= 12
                    flags.append(f'Old WordPress version detected')
        
        # Joomla detection
        if 'joomla' in html.lower():
            score -= 5
            flags.append('Joomla CMS detected (less common)')
        
        return (score, flags)


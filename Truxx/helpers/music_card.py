
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import aiohttp
import io
import random
import math

class MusicCard:
    def __init__(self):
        self.font_paths = [
            'utils/arial.ttf',
            'Truxx/helpers/arial.ttf',
            '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',
            '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
        ]
        
    def get_font(self, size, bold=False):
        """Get font with fallback support"""
        for path in self.font_paths:
            try:
                return ImageFont.truetype(path, size)
            except:
                continue
        return ImageFont.load_default()
    
    def create_frosted_glass(self, draw, x, y, width, height, radius=15):
        """Create a frosted glass effect rectangle"""
        # Create rounded rectangle with semi-transparent fill
        draw.rounded_rectangle(
            [x, y, x + width, y + height],
            radius=radius,
            fill=(20, 25, 40, 102)
        )
        
        # Add border
        draw.rounded_rectangle(
            [x, y, x + width, y + height],
            radius=radius,
            outline=(180, 200, 220, 76),
            width=1
        )
    
    def truncate_text(self, draw, text, max_width, font):
        """Truncate text to fit within max_width"""
        if draw.textlength(text, font=font) <= max_width:
            return text
        
        ellipsis = '...'
        truncated = text
        while draw.textlength(truncated + ellipsis, font=font) > max_width and len(truncated) > 0:
            truncated = truncated[:-1]
        return truncated + ellipsis
    
    def format_duration(self, ms):
        """Format duration from milliseconds to time string"""
        if ms is None or ms < 0:
            return '0:00'
        
        seconds = int((ms / 1000) % 60)
        minutes = int((ms / (1000 * 60)) % 60)
        hours = int(ms / (1000 * 60 * 60))
        
        if hours > 0:
            return f"{hours}:{minutes:02d}:{seconds:02d}"
        return f"{minutes}:{seconds:02d}"
    
    async def create_music_card(self, track_info, position=0, options=None):
        """
        Create a music card image
        
        track_info should be a dict with:
        - title: str
        - author: str
        - artwork_url: str
        - duration: int (milliseconds)
        - source: str (e.g., 'YouTube', 'Spotify', 'SoundCloud')
        """
        if options is None:
            options = {}
        
        width = options.get('width', 780)
        height = options.get('height', 260)
        margin = options.get('margin', 30)
        artwork_size = options.get('artwork_size', 180)
        
        # Create canvas
        img = Image.new('RGB', (width, height), (15, 19, 32))
        draw = ImageDraw.Draw(img, 'RGBA')
        
        artwork_x = margin
        artwork_y = margin
        info_x = artwork_x + artwork_size + 30
        content_width = width - info_x - margin
        
        # Create blurred background
        try:
            artwork_url = track_info.get('artwork_url')
            if artwork_url:
                async with aiohttp.ClientSession() as session:
                    async with session.get(artwork_url) as resp:
                        if resp.status == 200:
                            artwork_data = await resp.read()
                            bg_img = Image.open(io.BytesIO(artwork_data))
                            
                            # Scale and blur for background
                            scale = 1.2
                            scaled_width = int(width * scale)
                            scaled_height = int(height * scale)
                            bg_img = bg_img.resize((scaled_width, scaled_height), Image.Resampling.LANCZOS)
                            bg_img = bg_img.filter(ImageFilter.GaussianBlur(radius=10))
                            
                            # Center crop
                            offset_x = (scaled_width - width) // 2
                            offset_y = (scaled_height - height) // 2
                            bg_img = bg_img.crop((offset_x, offset_y, offset_x + width, offset_y + height))
                            
                            # Paste and darken
                            img.paste(bg_img, (0, 0))
                            
                            # Darken overlay
                            dark_overlay = Image.new('RGBA', (width, height), (0, 0, 0, 166))
                            img.paste(dark_overlay, (0, 0), dark_overlay)
        except Exception as e:
            print(f"Error creating background: {e}")
            # Fallback gradient background
            for y in range(height):
                ratio = y / height
                r = int(26 + (15 - 26) * ratio)
                g = int(31 + (19 - 31) * ratio)
                b = int(53 + (32 - 53) * ratio)
                draw.line([(0, y), (width, y)], fill=(r, g, b))
        
        # Draw artwork thumbnail
        try:
            artwork_url = track_info.get('artwork_url')
            if artwork_url:
                async with aiohttp.ClientSession() as session:
                    async with session.get(artwork_url) as resp:
                        if resp.status == 200:
                            artwork_data = await resp.read()
                            artwork_img = Image.open(io.BytesIO(artwork_data))
                            artwork_img = artwork_img.resize((artwork_size, artwork_size), Image.Resampling.LANCZOS)
                            
                            # Create rounded mask
                            mask = Image.new('L', (artwork_size, artwork_size), 0)
                            mask_draw = ImageDraw.Draw(mask)
                            mask_draw.rounded_rectangle([0, 0, artwork_size, artwork_size], radius=18, fill=255)
                            
                            # Paste with mask
                            img.paste(artwork_img, (artwork_x, artwork_y), mask)
                            
                            # Draw border
                            draw.rounded_rectangle(
                                [artwork_x - 1, artwork_y - 1, artwork_x + artwork_size + 1, artwork_y + artwork_size + 1],
                                radius=19,
                                outline=(180, 200, 220, 102),
                                width=2
                            )
        except Exception as e:
            print(f"Error loading artwork: {e}")
            # Draw placeholder
            draw.rounded_rectangle(
                [artwork_x, artwork_y, artwork_x + artwork_size, artwork_y + artwork_size],
                radius=18,
                fill=(100, 140, 180, 26)
            )
        
        # Draw text info - all left-aligned
        current_y = artwork_y + 15
        
        # Source text with shadow
        source = track_info.get('source', 'Unknown')
        source_font = self.get_font(18)
        
        # Add shadow for source text
        shadow_offset = 1
        for offset in range(3, 0, -1):
            draw.text((info_x + offset, current_y + offset), f"Playing from {source}", 
                     fill=(0, 0, 0, int(128 / offset)), font=source_font)
        draw.text((info_x, current_y), f"Playing from {source}", fill=(160, 176, 192), font=source_font)
        
        current_y += 30
        
        # Title with strong shadow/glow
        title = track_info.get('title', 'Unknown Title')
        title_font = self.get_font(38, bold=True)
        display_title = self.truncate_text(draw, title, content_width - 20, title_font)
        
        # Multiple shadow layers for depth
        for offset in range(4, 0, -1):
            draw.text((info_x + offset, current_y + offset), display_title, 
                     fill=(0, 0, 0, int(180 / offset)), font=title_font)
        
        # White glow effect
        for offset in [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (1, -1), (-1, 1)]:
            draw.text((info_x + offset[0], current_y + offset[1]), display_title, 
                     fill=(255, 255, 255, 40), font=title_font)
        
        # Main title text
        draw.text((info_x, current_y), display_title, fill=(255, 255, 255), font=title_font)
        
        current_y += 52
        
        # Artist with shadow
        author = track_info.get('author', 'Unknown Artist')
        artist_font = self.get_font(26)
        display_artist = self.truncate_text(draw, author, content_width - 20, artist_font)
        
        # Shadow for artist
        for offset in range(3, 0, -1):
            draw.text((info_x + offset, current_y + offset), display_artist, 
                     fill=(0, 0, 0, int(150 / offset)), font=artist_font)
        draw.text((info_x, current_y), display_artist, fill=(224, 232, 240), font=artist_font)
        
        current_y += 42
        
        # Time info with shadow
        duration = track_info.get('duration', 0)
        is_live = not duration or duration <= 0
        
        # Position is in milliseconds, so use it directly
        current_time = self.format_duration(position if position else 0)
        total_time = 'LIVE' if is_live else self.format_duration(duration)
        
        time_font = self.get_font(18)
        time_text = f"{current_time} / {total_time}"
        
        # Shadow for time
        for offset in range(2, 0, -1):
            draw.text((info_x + offset, current_y + offset), time_text, 
                     fill=(0, 0, 0, int(140 / offset)), font=time_font)
        draw.text((info_x, current_y), time_text, fill=(160, 176, 192), font=time_font)
        
        # Bottom branding text (right-aligned like JS version)
        bottom_y = height - 35
        branding_font = self.get_font(16, bold=True)
        branding_text = "Truxx"  # Matches JS version which uses "Dioxide"
        branding_bbox = draw.textbbox((0, 0), branding_text, font=branding_font)
        branding_width = branding_bbox[2] - branding_bbox[0]
        
        # Right-aligned with shadow
        branding_x = width - margin - branding_width - 40
        for offset in range(2, 0, -1):
            draw.text((branding_x + offset, bottom_y + offset), branding_text, 
                     fill=(0, 0, 0, int(100 / offset)), font=branding_font)
        draw.text((branding_x, bottom_y), branding_text, fill=(224, 232, 240), font=branding_font)
        
        # Convert to bytes
        output = io.BytesIO()
        img.save(output, format='PNG', optimize=True)
        output.seek(0)
        return output.getvalue()

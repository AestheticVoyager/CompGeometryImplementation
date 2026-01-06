import bisect
from typing import List, Tuple, Optional
import math

class Event:
    """Event point for sweep line algorithm"""
    def __init__(self, x: float, y: float, is_left: bool, index: int):
        self.x = x
        self.y = y
        self.is_left = is_left
        self.index = index
    
    def __lt__(self, other):
        if abs(self.x - other.x) > 1e-9:
            return self.x < other.x
        if abs(self.y - other.y) > 1e-9:
            return self.y < other.y
        return self.is_left < other.is_left
    
    def __repr__(self):
        return f"Event(x={self.x:.2f}, y={self.y:.2f}, {'left' if self.is_left else 'right'}, idx={self.index})"


class Segment:
    """Line segment for sweep line algorithm"""
    def __init__(self, x1: float, y1: float, x2: float, y2: float, index: int):
        self.x1 = min(x1, x2)
        self.y1 = y1 if x1 <= x2 else y2
        self.x2 = max(x1, x2)
        self.y2 = y2 if x1 <= x2 else y1
        self.index = index
        
        if abs(x2 - x1) < 1e-9:
            self.slope = float('inf')
            self.intercept = x1  # Store x-intercept for vertical lines
        else:
            self.slope = (y2 - y1) / (x2 - x1)
            self.intercept = y1 - self.slope * x1
    
    def get_y_at_x(self, x: float) -> float:
        """Get y-coordinate at given x (using linear interpolation)"""
        if abs(self.x2 - self.x1) < 1e-9:
            return self.y1
        return self.slope * x + self.intercept
    
    def __repr__(self):
        return f"Segment({self.x1:.2f},{self.y1:.2f}->{self.x2:.2f},{self.y2:.2f})"


class SweepLine:
    """Sweep line algorithm for detecting line segment intersections"""
    
    @staticmethod
    def orientation(p: Tuple[float, float], q: Tuple[float, float], r: Tuple[float, float]) -> int:
        """Return orientation of triplet (p, q, r)
        0 -> colinear, 1 -> clockwise, 2 -> counterclockwise
        """
        val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
        if abs(val) < 1e-9:
            return 0
        return 1 if val > 0 else 2
    
    @staticmethod
    def on_segment(p: Tuple[float, float], q: Tuple[float, float], r: Tuple[float, float]) -> bool:
        """Check if point q lies on segment pr"""
        return (q[0] <= max(p[0], r[0]) and q[0] >= min(p[0], r[0]) and
                q[1] <= max(p[1], r[1]) and q[1] >= min(p[1], r[1]))
    
    @staticmethod
    def segments_intersect(seg1: Segment, seg2: Segment) -> Optional[Tuple[float, float]]:
        """Check if two segments intersect and return intersection point if they do"""
        p1 = (seg1.x1, seg1.y1)
        q1 = (seg1.x2, seg1.y2)
        p2 = (seg2.x1, seg2.y1)
        q2 = (seg2.x2, seg2.y2)
        
        # Handle vertical segments
        if abs(seg1.x2 - seg1.x1) < 1e-9 and abs(seg2.x2 - seg2.x1) < 1e-9:
            # Both vertical
            if abs(seg1.x1 - seg2.x1) < 1e-9:
                # Check if they overlap
                y_min1, y_max1 = min(seg1.y1, seg1.y2), max(seg1.y1, seg1.y2)
                y_min2, y_max2 = min(seg2.y1, seg2.y2), max(seg2.y1, seg2.y2)
                if max(y_min1, y_min2) <= min(y_max1, y_max2):
                    # They overlap, return midpoint of overlap
                    y_overlap_min = max(y_min1, y_min2)
                    y_overlap_max = min(y_max1, y_max2)
                    return (seg1.x1, (y_overlap_min + y_overlap_max) / 2)
            return None
        elif abs(seg1.x2 - seg1.x1) < 1e-9:
            # seg1 is vertical
            x = seg1.x1
            y2 = seg2.get_y_at_x(x)
            if (min(seg2.x1, seg2.x2) <= x <= max(seg2.x1, seg2.x2) and
                min(seg1.y1, seg1.y2) <= y2 <= max(seg1.y1, seg1.y2)):
                return (x, y2)
            return None
        elif abs(seg2.x2 - seg2.x1) < 1e-9:
            # seg2 is vertical
            x = seg2.x1
            y1 = seg1.get_y_at_x(x)
            if (min(seg1.x1, seg1.x2) <= x <= max(seg1.x1, seg1.x2) and
                min(seg2.y1, seg2.y2) <= y1 <= max(seg2.y1, seg2.y2)):
                return (x, y1)
            return None
        
        # General case using orientation
        o1 = SweepLine.orientation(p1, q1, p2)
        o2 = SweepLine.orientation(p1, q1, q2)
        o3 = SweepLine.orientation(p2, q2, p1)
        o4 = SweepLine.orientation(p2, q2, q1)
        
        # General case
        if o1 != o2 and o3 != o4:
            # Calculate intersection point
            # Line1 represented as a1x + b1y = c1
            a1 = q1[1] - p1[1]
            b1 = p1[0] - q1[0]
            c1 = a1 * p1[0] + b1 * p1[1]
            
            # Line2 represented as a2x + b2y = c2
            a2 = q2[1] - p2[1]
            b2 = p2[0] - q2[0]
            c2 = a2 * p2[0] + b2 * p2[1]
            
            determinant = a1 * b2 - a2 * b1
            
            if abs(determinant) < 1e-9:
                return None
                
            x = (b2 * c1 - b1 * c2) / determinant
            y = (a1 * c2 - a2 * c1) / determinant
            
            return (x, y)
        
        # Special cases (colinear)
        if (o1 == 0 and SweepLine.on_segment(p1, p2, q1)):
            return ((p2[0] + min(max(p2[0], p1[0]), q1[0])) / 2,
                    (p2[1] + min(max(p2[1], p1[1]), q1[1])) / 2)
        if (o2 == 0 and SweepLine.on_segment(p1, q2, q1)):
            return ((q2[0] + min(max(q2[0], p1[0]), q1[0])) / 2,
                    (q2[1] + min(max(q2[1], p1[1]), q1[1])) / 2)
        if (o3 == 0 and SweepLine.on_segment(p2, p1, q2)):
            return ((p1[0] + min(max(p1[0], p2[0]), q2[0])) / 2,
                    (p1[1] + min(max(p1[1], p2[1]), q2[1])) / 2)
        if (o4 == 0 and SweepLine.on_segment(p2, q1, q2)):
            return ((q1[0] + min(max(q1[0], p2[0]), q2[0])) / 2,
                    (q1[1] + min(max(q1[1], p2[1]), q2[1])) / 2)
        
        return None
    
    @staticmethod
    def find_intersections(segments: List[Tuple[Tuple[float, float], Tuple[float, float]]]) -> List[Tuple[int, int, Tuple[float, float]]]:
        """Find all intersections between line segments.
        Returns list of (segment1_index, segment2_index, intersection_point)
        """
        n = len(segments)
        seg_objects = []
        events = []
        
        # Create segment objects and events
        for i, ((x1, y1), (x2, y2)) in enumerate(segments):
            seg = Segment(x1, y1, x2, y2, i)
            seg_objects.append(seg)
            events.append(Event(min(x1, x2), y1 if x1 <= x2 else y2, True, i))
            events.append(Event(max(x1, x2), y2 if x1 <= x2 else y1, False, i))
        
        # Sort events
        events.sort()
        
        # Status structure (active segments sorted by y at current x)
        # We'll store tuples of (y_at_current_x, segment_index)
        status = []
        intersections = []
        
        # Helper function to maintain status sorted by y at current x
        def update_status(x: float):
            """Update the status list for new x position"""
            # Sort by y at current x
            status.sort(key=lambda item: seg_objects[item[1]].get_y_at_x(x))
        
        # Process events
        i = 0
        while i < len(events):
            # Process all events at the same x coordinate
            current_x = events[i].x
            events_at_x = []
            
            # Collect all events at current x
            while i < len(events) and abs(events[i].x - current_x) < 1e-9:
                events_at_x.append(events[i])
                i += 1
            
            # Process left endpoints first (important for correctness)
            events_at_x.sort(key=lambda e: not e.is_left)
            
            for event in events_at_x:
                current_seg = seg_objects[event.index]
                
                if event.is_left:
                    # Insert segment into status
                    # First, update status for current x
                    update_status(current_x)
                    
                    # Get y at current x for this segment
                    y_at_x = current_seg.get_y_at_x(current_x)
                    
                    # Create a wrapper object for bisect
                    class StatusItem:
                        def __init__(self, y, idx):
                            self.y = y
                            self.idx = idx
                        
                        def __lt__(self, other):
                            return self.y < other.y
                    
                    # Find insertion position
                    new_item = StatusItem(y_at_x, event.index)
                    pos = bisect.bisect_left([StatusItem(seg_objects[item[1]].get_y_at_x(current_x), item[1]) 
                                             for item in status], new_item)
                    
                    # Insert into status
                    status.insert(pos, (y_at_x, event.index))
                    
                    # Check intersection with segment above
                    if pos > 0:
                        above_idx = status[pos - 1][1]
                        above_seg = seg_objects[above_idx]
                        intersect = SweepLine.segments_intersect(current_seg, above_seg)
                        if intersect:
                            intersections.append((event.index, above_idx, intersect))
                    
                    # Check intersection with segment below
                    if pos < len(status) - 1:
                        below_idx = status[pos + 1][1]
                        below_seg = seg_objects[below_idx]
                        intersect = SweepLine.segments_intersect(current_seg, below_seg)
                        if intersect:
                            intersections.append((event.index, below_idx, intersect))
                else:
                    # Remove segment from status
                    # Find segment in status
                    pos = -1
                    for j, (y, idx) in enumerate(status):
                        if idx == event.index:
                            pos = j
                            break
                    if pos != -1:
                        # Check intersection between new neighbors
                        if 0 < pos < len(status) - 1:
                            above_idx = status[pos - 1][1]
                            below_idx = status[pos + 1][1]
                            above_seg = seg_objects[above_idx]
                            below_seg = seg_objects[below_idx]
                            intersect = SweepLine.segments_intersect(above_seg, below_seg)
                            if intersect:
                                intersections.append((above_idx, below_idx, intersect))
                        # Remove segment
                        status.pop(pos)
            # Update status for next x coordinate
            if i < len(events):
                next_x = events[i].x
                update_status(next_x)
        # Remove duplicate intersections
        unique_intersections = []
        seen = set()
        for i, j, point in intersections:
            key = tuple(sorted((i, j)))
            if key not in seen:
                seen.add(key)
                unique_intersections.append((i, j, point))
        return unique_intersections


# Alternative simpler implementation using brute force for verification
class SweepLineSimple:
    """Simpler sweep line implementation for verification"""
    @staticmethod
    def find_intersections_simple(segments: List[Tuple[Tuple[float, float], Tuple[float, float]]]) -> List[Tuple[int, int, Tuple[float, float]]]:
        """Simple O(n²) implementation for verification"""
        n = len(segments)
        intersections = []
        for i in range(n):
            (x1, y1), (x2, y2) = segments[i]
            seg1 = Segment(x1, y1, x2, y2, i)
            for j in range(i + 1, n):
                (x3, y3), (x4, y4) = segments[j]
                seg2 = Segment(x3, y3, x4, y4, j)
                intersect = SweepLine.segments_intersect(seg1, seg2)
                if intersect:
                    intersections.append((i, j, intersect))
        return intersections


if __name__ == "__main__":
    segments1 = [
        ((0, 0), (4, 4)),   # Segment 0
        ((0, 4), (4, 0)),   # Segment 1
        ((1, 1), (3, 3)),   # Segment 2 (colinear with segment 0)
        ((2, 0), (2, 4)),   # Segment 3 (vertical)
    ]
    print("Test 1: Simple crossing segments")
    print("Using sweep line algorithm:")
    intersections = SweepLine.find_intersections(segments1)
    for i, j, (x, y) in intersections:
        print(f"  Segments {i} and {j} intersect at ({x:.2f}, {y:.2f})")
    print("\nUsing simple algorithm for verification:")
    intersections_simple = SweepLineSimple.find_intersections_simple(segments1)
    for i, j, (x, y) in intersections_simple:
        print(f"  Segments {i} and {j} intersect at ({x:.2f}, {y:.2f})")
    # Test case 2: No intersections
    segments2 = [
        ((0, 0), (1, 1)),
        ((2, 0), (3, 1)),
        ((0, 2), (1, 3)),
    ]
    print("\n" + "="*50)
    print("Test 2: No intersections")
    intersections = SweepLine.find_intersections(segments2)
    print(f"  Found {len(intersections)} intersections")
    # Test case 3: Multiple intersections
    segments3 = [
        ((0, 0), (5, 5)),
        ((0, 5), (5, 0)),
        ((0, 2), (5, 2)),
        ((2, 0), (2, 5)),
    ]
    print("\n" + "="*50)
    print("Test 3: Grid of segments")
    intersections = SweepLine.find_intersections(segments3)
    for i, j, (x, y) in intersections:
        print(f"  Segments {i} and {j} intersect at ({x:.2f}, {y:.2f})")
    # Test case 4: Parallel segments
    segments4 = [
        ((0, 0), (4, 0)),
        ((0, 1), (4, 1)),
        ((0, 2), (4, 2)),
        ((1, 0), (1, 3)),
        ((3, 0), (3, 3)),
    ]
    print("\n" + "="*50)
    print("Test 4: Parallel and perpendicular segments")
    intersections = SweepLine.find_intersections(segments4)
    print(f"  Found {len(intersections)} intersections:")
    for i, j, (x, y) in intersections:
        print(f"    Segments {i} and {j} intersect at ({x:.2f}, {y:.2f})")
    # Test case 5: Overlapping colinear segments
    segments5 = [
        ((0, 0), (5, 5)),
        ((1, 1), (4, 4)),
        ((2, 2), (6, 6)),
        ((3, 3), (7, 7)),
    ]
    print("\n" + "="*50)
    print("Test 5: Overlapping colinear segments")
    intersections = SweepLine.find_intersections(segments5)
    print(f"  Found {len(intersections)} intersections:")
    for i, j, (x, y) in intersections:
        print(f"    Segments {i} and {j} intersect at ({x:.2f}, {y:.2f})")

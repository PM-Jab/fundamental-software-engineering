// StudyTracker — Go Bonus Port
// ==============================
// Port the core data layer (SessionStore + sorting) to Go.
// This isn't the full CLI — just the data structures part.
//
// Run with:  go run tracker_go_bonus.go

package main

import (
	"encoding/json"
	"fmt"
	"os"
	"sort"
	"strings"
	"time"
)

// ===========================================================================
// DATA MODEL
// ===========================================================================

type Session struct {
	Topic     string `json:"topic"`
	Minutes   int    `json:"minutes"`
	Timestamp string `json:"timestamp"` // ISO format
}

func NewSession(topic string, minutes int) Session {
	return Session{
		Topic:     topic,
		Minutes:   minutes,
		Timestamp: time.Now().Format(time.RFC3339),
	}
}

func (s Session) FormattedTime() string {
	if s.Minutes >= 60 {
		h := s.Minutes / 60
		m := s.Minutes % 60
		if m > 0 {
			return fmt.Sprintf("%dh %dm", h, m)
		}
		return fmt.Sprintf("%dh", h)
	}
	return fmt.Sprintf("%dm", s.Minutes)
}

// ===========================================================================
// SESSION STORE
// ===========================================================================

type SessionStore struct {
	sessions   []Session
	byTopic    map[string][]Session // hash table: O(1) lookup
	undoStack  []Session            // stack for undo
	dataFile   string
}

func NewSessionStore(dataFile string) *SessionStore {
	store := &SessionStore{
		byTopic:  make(map[string][]Session),
		dataFile: dataFile,
	}
	store.load()
	return store
}

func (ss *SessionStore) load() {
	data, err := os.ReadFile(ss.dataFile)
	if err != nil {
		return // file doesn't exist yet — that's fine
	}
	var sessions []Session
	if err := json.Unmarshal(data, &sessions); err != nil {
		return
	}
	for _, s := range sessions {
		ss.addToMemory(s)
	}
}

func (ss *SessionStore) save() error {
	data, err := json.MarshalIndent(ss.sessions, "", "  ")
	if err != nil {
		return err
	}
	return os.WriteFile(ss.dataFile, data, 0644)
}

func (ss *SessionStore) addToMemory(s Session) {
	ss.sessions = append(ss.sessions, s)
	ss.byTopic[s.Topic] = append(ss.byTopic[s.Topic], s)
}

func (ss *SessionStore) Log(topic string, minutes int) Session {
	// TODO: Create session, add to memory, push to undoStack, save, return
	s := NewSession(topic, minutes)
	_ = s
	return Session{}
}

func (ss *SessionStore) Undo() (Session, bool) {
	// TODO: Pop from undoStack, remove from sessions, rebuild byTopic, save
	return Session{}, false
}

func (ss *SessionStore) rebuildByTopic() {
	ss.byTopic = make(map[string][]Session)
	for _, s := range ss.sessions {
		ss.byTopic[s.Topic] = append(ss.byTopic[s.Topic], s)
	}
}

// ===========================================================================
// SORTING (use YOUR merge sort from Week 10)
// ===========================================================================

type TopicTotal struct {
	Topic   string
	Minutes int
}

func (ss *SessionStore) GetTopicTotals() []TopicTotal {
	// Build totals
	totals := []TopicTotal{}
	for topic, sessions := range ss.byTopic {
		total := 0
		for _, s := range sessions {
			total += s.Minutes
		}
		totals = append(totals, TopicTotal{Topic: topic, Minutes: total})
	}

	// TODO: Sort using YOUR merge sort implementation
	// For now, uses sort.Slice as placeholder — replace with yours
	sort.Slice(totals, func(i, j int) bool {
		return totals[i].Minutes > totals[j].Minutes // descending
	})
	return totals
}

func (ss *SessionStore) Recent(n int) []Session {
	if n >= len(ss.sessions) {
		return ss.sessions
	}
	return ss.sessions[len(ss.sessions)-n:]
}

type TopicStats struct {
	Sessions    []Session
	TotalMins   int
	AvgMins     float64
	SessionCount int
}

func (ss *SessionStore) GetTopicStats(topic string) (TopicStats, bool) {
	sessions, ok := ss.byTopic[topic]
	if !ok {
		return TopicStats{}, false
	}
	total := 0
	for _, s := range sessions {
		total += s.Minutes
	}
	return TopicStats{
		Sessions:     sessions,
		TotalMins:    total,
		AvgMins:      float64(total) / float64(len(sessions)),
		SessionCount: len(sessions),
	}, true
}

// ===========================================================================
// DEMO / TESTS
// ===========================================================================

func formatMinutes(minutes int) string {
	if minutes == 0 {
		return "0m"
	}
	h := minutes / 60
	m := minutes % 60
	if h > 0 && m > 0 {
		return fmt.Sprintf("%dh %dm", h, m)
	}
	if h > 0 {
		return fmt.Sprintf("%dh", h)
	}
	return fmt.Sprintf("%dm", m)
}

func runDemo() {
	// Use a temp file for demo
	store := NewSessionStore("demo_sessions.json")
	defer os.Remove("demo_sessions.json")

	// Log some sessions
	sessions := []struct {
		topic   string
		minutes int
	}{
		{"Data Structures", 60},
		{"Algorithms", 45},
		{"HTML", 30},
		{"Git", 20},
		{"Data Structures", 90},
		{"Algorithms", 60},
	}

	fmt.Println("Logging sessions...")
	for _, s := range sessions {
		store.Log(s.topic, s.minutes)
		fmt.Printf("  ✓ Logged %s (%dm)\n", s.topic, s.minutes)
	}

	fmt.Println()
	fmt.Println("Topic Summary (sorted by time):")
	fmt.Println(strings.Repeat("=", 40))
	fmt.Printf("%-25s %10s\n", "Topic", "Total Time")
	fmt.Printf("%-25s %10s\n", strings.Repeat("-", 25), strings.Repeat("-", 10))
	for _, t := range store.GetTopicTotals() {
		fmt.Printf("%-25s %10s\n", t.Topic, formatMinutes(t.Minutes))
	}

	fmt.Println()
	fmt.Println("Undo last session...")
	if removed, ok := store.Undo(); ok {
		fmt.Printf("  Removed: %s (%s)\n", removed.Topic, removed.FormattedTime())
	}

	fmt.Println()
	fmt.Println("Data Structures stats:")
	if stats, ok := store.GetTopicStats("Data Structures"); ok {
		fmt.Printf("  Sessions:   %d\n", stats.SessionCount)
		fmt.Printf("  Total:      %s\n", formatMinutes(stats.TotalMins))
		fmt.Printf("  Average:    %s\n", formatMinutes(int(stats.AvgMins)))
	}
}

func main() {
	fmt.Println(strings.Repeat("=", 50))
	fmt.Println("StudyTracker — Go Bonus Port")
	fmt.Println(strings.Repeat("=", 50))
	fmt.Println()
	runDemo()
	fmt.Println()
	fmt.Println("DONE. Now go make the Python version work, then compare.")
}

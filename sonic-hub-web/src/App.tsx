import { EventPage, EventsIndex } from './pages/Events';
import { BrowserRouter, Navigate, Route, Routes } from 'react-router-dom';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import Shell from './components/Shell';
import Home from './pages/Home';
import Timeline from './pages/Timeline';
import Journal from './pages/Journal';
import Post from './pages/Post';
import Photos from './pages/Photos';
import { AlbumPage, AlbumsIndex } from './pages/Albums';
import Region from './pages/Region';
import { AngelsIndex, ChatReader, PersonPage } from './pages/Angels';
import RankingsPage from './pages/Rankings';
import { ForumIndex, ForumPage, ForumThreadPage } from './pages/Forum';
import SeriesPage from './pages/Series';
import Money from './pages/Money';
import Quests from './pages/Quests';
import Portal from './pages/Portal';
import { MemoriesIndex, MemoryPage } from './pages/Memories';
import { DreamPage, DreamsIndex } from './pages/Dreams';
import { GamePage, GameSeriesPage, GamesIndex } from './pages/Games';
import GamePlayPage from './pages/GamePlay';
import { ListPage, MusicIndex } from './pages/Music';
import Spotify, { SongPage, TrackPage } from './pages/Spotify';

const qc = new QueryClient({ defaultOptions: { queries: { retry: 1, refetchOnWindowFocus: false } } });

/** The routes on their own, so a router of another kind (tests, demos) can host them. */
export function AppRoutes() {
  return (
    <Routes>
      <Route element={<Shell />}>
        <Route index element={<Home />} />
        <Route path="timeline" element={<Timeline />} />
        <Route path="journal" element={<Journal />} />
        <Route path="journal/id/:id" element={<Post />} />
        <Route path="journal/series" element={<SeriesPage />} />
        <Route path="journal/:slug" element={<Post />} />
        <Route path="memories" element={<MemoriesIndex />} />
        <Route path="memories/events" element={<EventsIndex />} />
        <Route path="memories/events/:id" element={<EventPage />} />
        <Route path="memories/:id" element={<MemoryPage />} />
        <Route path="dreams" element={<DreamsIndex />} />
        <Route path="dreams/:id" element={<DreamPage />} />
        <Route path="photos" element={<Photos />} />
        <Route path="photos/albums" element={<AlbumsIndex />} />
        <Route path="photos/albums/:id" element={<AlbumPage />} />
        <Route path="tags/:name" element={<Region />} />
        <Route path="angels" element={<AngelsIndex />} />
        <Route path="angels/rankings" element={<RankingsPage />} />
        <Route path="angels/:id" element={<PersonPage />} />
        <Route path="angels/:id/chat/:archiveId" element={<ChatReader />} />
        <Route path="forum" element={<ForumIndex />} />
        <Route path="forum/t/:id" element={<ForumThreadPage />} />
        <Route path="forum/:key" element={<ForumPage />} />
        <Route path="money" element={<Money />} />
        <Route path="quests" element={<Quests />} />
        <Route path="portal" element={<Portal />} />
        <Route path="games" element={<GamesIndex />} />
        <Route path="games/series/:key" element={<GameSeriesPage />} />
        <Route path="games/play/:pkg" element={<GamePlayPage />} />
        <Route path="games/:key" element={<GamePage />} />
        <Route path="music" element={<MusicIndex />} />
        <Route path="music/lists/:key" element={<ListPage />} />
        <Route path="music/spotify" element={<Spotify />} />
        <Route path="music/spotify/song/:id" element={<SongPage />} />
        <Route path="music/songs/:key" element={<TrackPage />} />
        {/* Huyền học and Bóng đá have their own sites now: old links land on the portal */}
        <Route path="huyen-hoc/*" element={<Navigate to="/portal" replace />} />
        <Route path="football" element={<Navigate to="/portal" replace />} />
        <Route path="*" element={<Navigate to="/" replace />} />
      </Route>
    </Routes>
  );
}

export default function App() {
  return (
    <QueryClientProvider client={qc}>
      <BrowserRouter>
        <AppRoutes />
      </BrowserRouter>
    </QueryClientProvider>
  );
}
